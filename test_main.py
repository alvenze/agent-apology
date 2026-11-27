"""Tests for the apology entry program.

Run with: python3 -m unittest test_main -v
"""

import unittest

import main


class RenderTests(unittest.TestCase):
    def test_line_within_gate(self):
        line = main.render()
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 200)

    def test_exactly_one_sentence(self):
        line = main.render()
        terminals = sum(line.count(mark) for mark in ".!?")
        self.assertEqual(terminals, 1)
        self.assertTrue(line.endswith("?"))

    def test_render_is_deterministic(self):
        self.assertEqual(main.render(), main.render())

    def test_no_padding_or_newlines(self):
        line = main.render()
        self.assertEqual(line, line.strip())
        self.assertNotIn("\n", line)


if __name__ == "__main__":
    unittest.main()
