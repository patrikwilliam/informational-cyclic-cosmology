"""Regression checks for the verification runner's fail-closed parsers."""

import unittest

from verify import check_false_control, parse_axioms


class AuditTests(unittest.TestCase):
    def test_allowed_and_empty(self):
        result = parse_axioms("'M.a' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
                              "'M.b' does not depend on any axioms\n", {"M.a", "M.b"})
        self.assertEqual(result["M.b"], [])

    def test_extra_axiom_rejected(self):
        with self.assertRaises(RuntimeError):
            parse_axioms("'M.a' depends on axioms: [sorryAx]", {"M.a"})

    def test_missing_duplicate_and_extra_rejected(self):
        line = "'M.a' depends on axioms: [propext]\n"
        for text, expected in ((line, {"M.a", "M.b"}), (line + line, {"M.a"}),
                               (line, {"M.b"})):
            with self.subTest(text=text, expected=expected), self.assertRaises(RuntimeError):
                parse_axioms(text, expected)

    def test_arithmetic_rejection(self):
        check_false_control("Negative.lean:4:2: error: unsolved goals\n⊢ False\n")

    def test_other_failure_rejected(self):
        for text in ("error: unknown identifier\n⊢ False", "error: unsolved goals\n⊢ x = y",
                     "error: unsolved goals\n⊢ False\nerror: unknown module", ""):
            with self.subTest(text=text), self.assertRaises(RuntimeError):
                check_false_control(text)


if __name__ == "__main__":
    unittest.main()
