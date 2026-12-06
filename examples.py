"""Three small, authored examples: supported, unsupported, and mixed."""

from grounded import check

CASES = [
    {
        "name": "supported",
        "reference": "Standard shipping takes 3 to 5 business days.",
        "answer": "Standard shipping takes 3 to 5 business days.",
        "expected": ["supported"],
    },
    {
        "name": "unsupported",
        "reference": "Standard shipping takes 3 to 5 business days.",
        "answer": "We deliver on Sundays for free.",
        "expected": ["unsupported"],
    },
    {
        "name": "in between",
        "reference": "Standard shipping takes 3 to 5 business days.",
        "answer": "Standard shipping takes 3 to 5 business days and costs $4.",
        "expected": ["partially_supported"],
    },
]


def run_examples() -> None:
    for case in CASES:
        results = check(case["reference"], case["answer"])
        actual = [result.verdict for result in results]
        assert actual == case["expected"], f"{case['name']}: expected {case['expected']}, got {actual}"
        print(f"PASS {case['name']}: {actual[0]}")


if __name__ == "__main__":
    run_examples()

