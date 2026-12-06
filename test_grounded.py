import unittest

from examples import CASES
from grounded import check


class GroundedCheckerTests(unittest.TestCase):
    def test_three_examples(self):
        for case in CASES:
            with self.subTest(case=case["name"]):
                actual = [v.verdict for v in check(case["reference"], case["answer"])]
                self.assertEqual(actual, case["expected"])

    def test_checks_each_answer_sentence(self):
        results = check("Returns are accepted within 30 days.", "Returns are accepted within 30 days. Refunds take 2 days.")
        self.assertEqual([v.verdict for v in results], ["supported", "unsupported"])


if __name__ == "__main__":
    unittest.main()

