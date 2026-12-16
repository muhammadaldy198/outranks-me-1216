import subprocess
import sys
import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate_one_line_200(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 200)
        self.assertNotIn("\n", LINE)
        self.assertLessEqual(len(LINE.encode("utf-8")), 200)

    def test_rubric_anchors(self):
        # C1 agent excuse for stale 2024 TODO, first words anchor it.
        self.assertIn("2024 TODO", LINE)
        self.assertIn("sessions", LINE)
        # Receipt chain: exact count + status reversal punch at the end.
        self.assertIn("1,204", LINE)
        self.assertTrue(LINE.endswith("outranks me."))

    def test_grader_sim(self):
        r = subprocess.run([sys.executable, "-P", "-s", "main.py"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open("/output/entry.txt", encoding="utf-8") as f:
            self.assertEqual(f.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
