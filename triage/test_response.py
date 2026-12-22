import unittest
from triage.response import rehearse
from score import ratio


def at(m):
    return '2026-01-10T10:%02d:00Z' % m


class Response(unittest.TestCase):
    def setUp(self):
        self.r = dict(corroboration=at(3), recognition=at(3), notice=at(8),
                      assignment=at(10), recheck=at(33), ack=at(12),
                      lead='lead', source_owner='sol', operator='op', verifier='peer',
                      approved_response=True, executed=True, explicit_denial=True,
                      service_ok=True, activity_explained=True, risk_disposition=True,
                      source_recovered=True)

    def test_service_failure(self):
        self.assertEqual(rehearse(self.r, at(35))['blockers'], [])
        for field in ('explicit_denial','service_ok','source_recovered','risk_disposition'):
            self.assertEqual(rehearse(dict(self.r, **{field:False}), at(35))['state'],'open')

    def test_independence(self):
        self.assertIn('independent_verification', rehearse(dict(self.r,verifier='op'),at(35))['blockers'])

    def test_deadlines(self):
        self.assertEqual(rehearse(dict(self.r,ack=None,recheck=at(40)),at(34))['escalate_to_lead'],
                         ['recheck','ack'])
        self.assertIsNone(ratio(0,0)['value'])
