import unittest
import study as s


class StudyChecks(unittest.TestCase):
    def test_gap(self):
        rows = [dict(id=1, seconds=t, x=t, y=0) for t in (0, 0.4, 2)]
        self.assertEqual([r[-1] for r in s.speeds(rows)], ["", 1, ""])

    def test_order(self):
        self.assertRaises(
            ValueError, list, s.speeds([dict(id=2, seconds=1, x=0, y=1)] * 2)
        )
