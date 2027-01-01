import unittest
import main as m


class Checks(unittest.TestCase):
    def test_gap(self):
        h = {}
        m.observe(h, 1, 0, 0, 0, 30)
        self.assertEqual(m.observe(h, 1, 2, 6, 8, 30), 150)

    def test_fps(self):
        self.assertRaises(ValueError, m.observe, {}, 1, 1, 0, 0, 0)

    def test_reset(self):
        self.assertIsNone(m.observe({1: (0, 2, 3)}, 1, 40, 3, 4, 30))
