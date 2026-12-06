# AnchorCheck

A lightweight checker for seeing which answer claims have an anchor in the source policy.

A tiny, dependency-free Python CLI that checks each sentence in an answer against a policy reference. It reports a verdict, the best-matching reference sentence, and lexical word coverage.

## Run it

Requires Python 3.10 or newer; no installation or API key is needed.

```sh
python grounded.py --reference reference.txt --answer "Standard shipping takes 3 to 5 business days."
```

Use `--json` for machine-readable output:

```sh
python grounded.py --reference reference.txt --answer "Returns are accepted within 30 days." --json
```

Run the three authored examples or the tests with one command each:

```sh
python examples.py
python -m unittest -v
```

## Verdicts

- `supported`: all non-stopwords in the claim appear in one reference sentence.
- `partially_supported`: at least half appear in the best-matching sentence.
- `unsupported`: fewer than half appear, or the claim has no meaningful words.

Claims are answer sentences, so a sentence that combines a supported fact with an unsupported detail generally becomes `partially_supported`. Evidence is the single reference sentence with the most overlapping words.

## What it misses

This is a lexical baseline, not a language-understanding system. It can miss paraphrases ("five weekdays" versus "5 business days"), mistake shared words for support, and fail to reason about negation, quantities, or contradictions. It also treats each sentence independently and does not check whether the answer omitted required policy facts. A next improvement would be claim-level semantic matching with explicit contradiction detection, while keeping the cited evidence visible for human review.

