import unittest
from report import summary


class Calls(unittest.TestCase):
    def test_denominator(self):
        rows = [(0, 1, 'in', False), (1, 1, 'out', False), (2, 1, 'in', True)]
        self.assertEqual(summary(rows), dict(inbound=2, missed=1, reached=0, miss_rate=50))

    def test_window(self):
        for delay, expected in [(30, 1), (31, 0)]:
            self.assertEqual(summary([(delay, 1, 'out', True), (0, 1, 'in', False)])['reached'], expected)

    def test_no_double_count(self):
        rows = [(0, 1, 'in', False)] * 2 + [(2, 2, 'out', True), (3, 1, 'out', True)]
        self.assertEqual(summary(rows)['reached'], 1)

    def test_empty(self):
        self.assertIsNone(summary([])['miss_rate'])
