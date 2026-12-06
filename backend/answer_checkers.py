"""Per-problem answer checkers for problems where several different outputs are correct.

The judge first compares the output with the stored expected output (output_compare). Only when
that fails does it ask the checker registered here, so a checker can only accept more answers,
never reject one the plain comparison accepts.

    checker(case_input, got, expected) -> bool
"""
from typing import Callable, Dict, Optional

Checker = Callable[[str, str, str], bool]


def _longest_palindromic_substring(case_input: str, got: str, expected: str) -> bool:
    """Any palindromic substring of the input with the same length as the expected one is correct
    ("babad" -> "bab" or "aba")."""
    s = (case_input or "").split("\n")[0].strip("\r")
    got = (got or "").strip("\r\n")
    expected = (expected or "").strip("\r\n")
    if not got or len(got) != len(expected):
        return False
    return got == got[::-1] and got in s


CHECKERS: Dict[str, Checker] = {
    "Longest Palindromic Substring": _longest_palindromic_substring,
}


def get_checker(title: str) -> Optional[Checker]:
    return CHECKERS.get((title or "").strip())
