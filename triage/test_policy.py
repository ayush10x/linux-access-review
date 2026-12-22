import unittest
from triage import replay


def at(minute):
    return f"2026-01-01T00:{minute:02d}:00Z"


def sample():
    scope = dict(host="guest", actor="operator", account="lab", group="ops", action="grant")
    return dict(**scope, id="C", source="native", event="E", evidence="O", time=at(1),
                skew=0, arrival=at(2), cutoffs=[at(2)], result="success",
                before=False, after=True, member=True, critical=True,
                health=[dict(id="H", at=at(1), channel="healthy", feed="healthy")],
                approvals=[dict(**scope, id="A", at=at(0), start=at(1), end=at(3))])


def routes(*rows):
    return [d["route"] for d in replay(list(rows))[0] if d["policy"] == "revised"]


class Tests(unittest.TestCase):
    def test_exact_boundary(self):
        row = sample()
        self.assertEqual(routes(row), ["close"])
        row["time"] = "2026-01-01T01:01:00+01:00"
        self.assertEqual(routes(row), ["close"])
        row["skew"] = 1
        self.assertEqual(routes(row), ["provisional"])

    def test_scope(self):
        for key in ["actor", "host", "account", "group", "action"]:
            row = sample()
            row["approvals"][0][key] = "other"
            self.assertEqual(routes(row), ["escalate"])
            row["approvals"][0][key] = "*"
            self.assertEqual(routes(row), ["provisional"])

    def test_expired(self):
        row = sample()
        row["approvals"][0].update(start=at(0), end=at(0))
        self.assertEqual(routes(row), ["escalate"])

    def test_late(self):
        row = sample()
        row["approvals"][0]["at"] = at(3)
        row["cutoffs"] += [at(4), at(3)]
        self.assertEqual(routes(row), ["escalate", "close"])
        self.assertEqual(replay([row])[0][1]["approvals"], [])

    def test_recovery(self):
        row = sample()
        row["health"].append(dict(id="H2", at=at(10), channel="healthy", feed="healthy"))
        row["cutoffs"] = [at(8), at(9), at(10)]
        self.assertEqual(routes(row), ["close", "provisional", "close"])
        self.assertEqual(len(replay([row])[2]), 2)

    def test_duplicate(self):
        row = sample()
        self.assertEqual(replay([row]), replay([row, row]))
        self.assertEqual(routes(row, dict(row, id="C2", event="E2")), ["close", "close"])
        self.assertEqual(routes(row, dict(row, member=False)), ["investigate"])

    def test_conflicting_and_missing(self):
        for field, value in [("time", None), ("skew", None), ("actor", "unknown"),
                             ("approvals", None), ("health", [{}])]:
            self.assertEqual(routes(dict(sample(), **{field: value})), ["provisional"])
        row = sample()
        row["approvals"].append(dict(row["approvals"][0], actor="other"))
        self.assertEqual(routes(row), ["provisional"])

    def test_attempt_and_gap(self):
        row = dict(sample(), result="failed", after=False, member=False)
        self.assertEqual(routes(row), ["attempt"])
        self.assertEqual(routes(dict(row, member=True)), ["investigate"])
        self.assertEqual(routes(dict(row, action="heartbeat", health=[])), ["gap"])
        self.assertEqual(routes(dict(row, action="heartbeat")), ["quiet"])

    def test_rejected(self):
        for value in ({"approved": False}, {"status": "rejected"}):
            row = sample()
            row["approvals"][0].update(value)
            self.assertEqual(routes(row), ["provisional"])
