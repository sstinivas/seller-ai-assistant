import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assistant import classify, draft_reply

LISTING = {"item": "Example", "price_sgd": 50, "available": True,
           "meetup": "Bugis MRT", "condition": "Used, working"}

class TestAssistant(unittest.TestCase):
    def test_classify_and_draft(self):
        self.assertEqual(classify("is this still available?"), "availability")
        self.assertIn("S$50", draft_reply("is this still available?", LISTING))
        self.assertIn("Draft only", draft_reply("hello", LISTING))

if __name__ == "__main__":
    unittest.main()
