"""Synthetic response rehearsal. No state changes or notification transport."""
from datetime import timedelta
from . import timestamp, utc, known


def rehearse(record, cutoff):
    now = timestamp(cutoff)
    pending = []
    overdue = []
    due = {}
    for start, end, minutes in [('corroboration', 'notice', 15),
                                 ('recognition', 'assignment', 30),
                                 ('recognition', 'recheck', 30),
                                 ('notice', 'ack', 15)]:
        if not record.get(start) or timestamp(record[start]) > now:
            pending.append(start)
            continue
        then = timestamp(record[start])
        limit = then + timedelta(minutes=minutes)
        due[end] = utc(limit)
        actual = timestamp(record[end]) if record.get(end) else None
        if not actual or actual > now or actual < then:
            pending.append(end)
            if now > limit:
                overdue.append(end)
        elif actual > limit:
            overdue.append(end)
    for field in ('approved_response', 'executed', 'explicit_denial', 'service_ok',
                  'activity_explained', 'risk_disposition', 'source_recovered'):
        if record.get(field) is not True:
            pending.append(field)
    if not all(known(record.get(k)) for k in ('operator','verifier','lead','source_owner')):
        pending.append('roles')
    if record.get('operator') == record.get('verifier'):
        pending.append('independent_verification')
    return dict(state='open' if pending else 'eligible for human review',
                blockers=sorted(set(pending)), escalate_to_lead=overdue, due=due)
