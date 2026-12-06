"""A small, deterministic reference-grounding checker."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9]+(?:['’][a-z0-9]+)?")
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+|\n+")
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "is", "it", "of", "on", "or", "our", "the",
    "their", "this", "to", "we", "will", "with", "you", "your",
}


def sentences(text: str) -> list[str]:
    return [part.strip() for part in SENTENCE_RE.split(text.strip()) if part.strip()]


def terms(text: str) -> set[str]:
    return {word for word in WORD_RE.findall(text.lower()) if word not in STOP_WORDS}


@dataclass
class ClaimVerdict:
    claim: str
    verdict: str
    evidence: str | None
    coverage: float


def check(reference: str, answer: str) -> list[ClaimVerdict]:
    """Classify each answer sentence by lexical coverage in its best source sentence.

    `supported` means every non-stopword in the claim occurs in one reference
    sentence. `partially_supported` means at least half do. This is evidence of
    word overlap, not a semantic entailment guarantee.
    """
    source = [(sentence, terms(sentence)) for sentence in sentences(reference)]
    verdicts = []
    for claim in sentences(answer):
        claim_terms = terms(claim)
        if not claim_terms:
            verdicts.append(ClaimVerdict(claim, "unsupported", None, 0.0))
            continue
        best_sentence, best_terms = max(
            source, key=lambda item: len(claim_terms & item[1]), default=(None, set())
        )
        overlap = len(claim_terms & best_terms)
        coverage = overlap / len(claim_terms)
        if coverage == 1:
            verdict = "supported"
        elif coverage >= 0.5:
            verdict = "partially_supported"
        else:
            verdict = "unsupported"
        verdicts.append(ClaimVerdict(claim, verdict, best_sentence if overlap else None, round(coverage, 3)))
    return verdicts


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference text.")
    parser.add_argument("--reference", required=True, type=Path, help="UTF-8 reference text file")
    parser.add_argument("--answer", required=True, help="Answer text to check")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()
    results = [asdict(item) for item in check(args.reference.read_text(encoding="utf-8"), args.answer)]
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for item in results:
            print(f"[{item['verdict']}] {item['claim']}")
            if item["evidence"]:
                print(f"  evidence: {item['evidence']}")
            print(f"  word coverage: {item['coverage']:.0%}")


if __name__ == "__main__":
    main()

