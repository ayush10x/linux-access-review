"""Read-only replay of simulated grant observations."""
from datetime import datetime, timedelta, timezone
import json
import hashlib
import re

SCOPE = ("actor", "host", "account", "group", "action")
TTL = timedelta(minutes=7)


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError("expected timestamp")
    t = datetime.fromisoformat(value)
    if t.tzinfo is None:
        raise ValueError("missing offset")
    return t.astimezone(timezone.utc)


def utc(t):
    return t.isoformat().replace("+00:00", "Z")


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def known(value):
    return (isinstance(value, str) and value not in ("unknown", "null")
            and re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*", value))


def visible(entries, now):
    if not isinstance(entries, list):
        return [], True
    valid, invalid = [], False
    for e in entries:
        try:
            if timestamp(e["at"]) <= now:
                if known(e["id"]):
                    valid.append(e)
                else:
                    invalid = True
        except (KeyError, TypeError, ValueError):
            invalid = True
    return sorted(valid, key=lambda e: (timestamp(e["at"]), e["id"])), invalid


def coverage(row, now):
    reports, invalid = visible(row.get("health"), now)
    last = timestamp(reports[-1]["at"]) if reports else None
    latest = [r for r in reports if timestamp(r["at"]) == last]

    def healthy(field):
        return bool(last and not invalid and now - last <= TTL
                    and all(r.get(field) == "healthy" for r in latest))

    return healthy("channel"), healthy("feed"), [r["id"] for r in latest]


def authorize(row, now):
    tickets, invalid = visible(row.get("approvals"), now)
    ids = [t["id"] for t in tickets]
    pending = ("pending", ids)
    skew = row.get("skew")
    if (invalid or type(skew) is not int or not 0 <= skew <= 86400
            or not all(known(row.get(k)) for k in SCOPE)):
        return pending
    try:
        event = timestamp(row["time"])
        if event > timestamp(row["arrival"]):
            return pending
        delta = timedelta(seconds=skew)
        matches, seen = 0, {}
        for ticket in tickets:
            key = ticket["id"]
            if key in seen:
                if seen[key] != ticket:
                    return pending
                continue
            seen[key] = ticket
            if not all(known(ticket.get(k)) for k in SCOPE):
                return pending
            if any(row[k] != ticket[k] for k in SCOPE):
                continue
            if ticket.get("approved", True) is not True or ticket.get("status", "approved") != "approved":
                return pending
            start, end = timestamp(ticket["start"]), timestamp(ticket["end"])
            if end < start:
                return pending
            if start <= event - delta and event + delta <= end:
                matches += 1
            elif event + delta >= start and event - delta <= end:
                return pending
        if matches > 1:
            return pending
        return ("approved" if matches else "unmatched"), ids
    except (TypeError, ValueError, KeyError, OverflowError):
        return pending


def corroborate(row, conflict):
    if conflict or row.get("action") != "grant" or not all(
            known(row.get(k)) for k in ("account", "group", "evidence")):
        return "unknown"
    if row.get("before") is False:
        if row.get("after") is True and row.get("member") is True and row.get("result") == "success":
            return "yes"
        if row.get("after") is False and row.get("member") is False and row.get("result") == "failed":
            return "no"
    return "unknown"


ACTIONS = {
    "review": ("analyst", "Check approval scope and access"),
    "close": ("analyst", "Retain evidence and reopen on contradiction"),
    "quiet": ("analyst", "Continue monitoring"),
    "escalate": ("incident-lead", "Request scoped response decision"),
    "provisional": ("incident-lead", "Request acknowledgment and confirm authorization"),
    "attempt": ("analyst", "Pivot to repeat attempts and fresh access check"),
    "investigate": ("analyst", "Reconcile native event, ticket and fresh access"),
    "gap": ("source-owner", "Collect alternate native evidence and recheck marker"),
}


def decide(row, now, conflict, policy):
    channel, feed, health = coverage(row, now)
    effective = corroborate(row, conflict)
    auth, tickets = "na", []
    if effective == "yes":
        route = "review"
        if policy == "revised":
            auth, tickets = authorize(row, now)
            if not (channel and feed):
                auth = "pending"
            route = {"approved": "close", "unmatched": "escalate",
                     "pending": "investigate" if row.get("critical") is False else "provisional"}[auth]
    elif effective == "no":
        route = "attempt"
    elif conflict:
        route = "investigate"
    elif not (channel and feed):
        route = "gap"
    elif row.get("action") == "heartbeat":
        route = "quiet"
    else:
        route = "investigate"
    owner, followup = ACTIONS[route]
    return dict(id=row["id"], policy=policy, effective=effective, authorization=auth,
                route=route, channel=channel, feed=feed, conflict=conflict,
                owner=owner, next=followup, approvals=tickets, health=health,
                urgency="urgent" if route in ("provisional", "escalate") else "routine",
                evidence=row.get("evidence"), event=row["event"], host=row["host"],
                source=row["source"], account=row.get("account"))


def replay(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected nonempty array")
    groups, cases = {}, {}
    for row in rows:
        identity = tuple(row[k] for k in ("host", "source", "event"))
        if not all(known(k) for k in (*identity, row["id"])):
            raise ValueError("invalid identity")
        if cases.setdefault(row["id"], identity) != identity:
            raise ValueError("reuse of case ID for distinct events")
        groups.setdefault(identity, []).append(row)
    history, issues, latest = [], [], []
    for key, deliveries in sorted(groups.items()):
        deliveries.sort(key=lambda r: (timestamp(r["arrival"]), r["id"], digest(r)))
        first = deliveries[0]
        times = {timestamp(c) for r in deliveries for c in r["cutoffs"]}
        if not times or min(times) < timestamp(first["arrival"]) or max(times) < timestamp(deliveries[-1]["arrival"]):
            raise ValueError("cutoffs must cover arrivals")
        previous = {}
        for now in sorted(times):
            received = [r for r in deliveries if timestamp(r["arrival"]) <= now]
            payloads = sorted({digest({k: v for k, v in r.items()
                                       if k not in ("arrival", "cutoffs", "id")}) for r in received})
            for policy in ("baseline", "revised"):
                decision = decide(first, now, len(payloads) > 1, policy)
                decision["payloads"] = payloads
                old = previous.get(policy)
                if old and all(old[k] == v for k, v in decision.items()):
                    continue
                decision.update(cutoff=utc(now), revision=old["revision"] + 1 if old else 1)
                previous[policy] = decision
                history.append(decision)
                if policy == "revised":
                    for field, owner in (("channel", "telemetry-owner"), ("feed", "change-owner")):
                        if not decision[field] or (field == "feed" and decision["authorization"] == "pending"):
                            issues.append(dict(id=first["id"], field=field, owner=owner, at=utc(now),
                                               recheck_due=utc(now + timedelta(minutes=30)),
                                               alternate="native journal and lead confirmation"))
        latest.extend(previous.values())
    history.sort(key=lambda d: (timestamp(d["cutoff"]), d["id"], d["policy"]))
    return history, latest, issues
