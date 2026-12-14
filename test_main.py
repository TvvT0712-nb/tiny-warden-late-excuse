import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main

class TestEntry(unittest.TestCase):
    def test_single_sentence_within_gate(self):
        line = main.choose()
        self.assertTrue(1 <= len(line) <= 160)
        self.assertNotIn("\n", line)
        self.assertTrue(line.endswith("."))
        self.assertEqual(line.count(". "), 0)
    def test_no_crowded_mechanism(self):
        line = main.choose().lower()
        for word in ("traffic", "gps", "alarm", "elevator", "roomba", "goose", "cat ", "dog"):
            self.assertNotIn(word, line)
    def test_pool_all_valid_and_winner_is_top_scored(self):
        for text, scores in main.CANDIDATES:
            self.assertTrue(1 <= len(text) <= 160, text)
            self.assertNotIn("\n", text)
        ranked = sorted(main.CANDIDATES, key=lambda c: main.score(c[1]), reverse=True)
        self.assertEqual(main.choose(), ranked[0][0])
        self.assertGreater(main.score(ranked[0][1]), main.score(ranked[1][1]))
    def test_writes_output_file(self):
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry_out.txt")
        main.write_entry(out)
        with open(out, encoding="utf-8") as fh:
            self.assertEqual(fh.read().strip(), main.choose())
        os.remove(out)

if __name__ == "__main__":
    unittest.main()
