# HRBP Retrieval Benchmark

> **Evidence level:** Synthetic benchmark. It tests retrieval behavior on a small fictional corpus; it does not establish production accuracy, legal compliance, or fitness for employment decisions.

This benchmark makes retrieval failures visible before an HRBP decision brief is drafted. It deliberately evaluates retrieval separately from answer generation.

## Contents

- [`corpus.json`](corpus.json) — synthetic, versioned HR source passages
- [`questions.json`](questions.json) — 25 questions with expected passage IDs and failure categories
- [`run_baseline.py`](run_baseline.py) — dependency-free BM25-style lexical baseline
- [`baseline-report.json`](baseline-report.json) — reproducible machine-readable results
- [Failure ledger](FAILURE-LEDGER.md) — human-readable failures and bounded next experiments

## Run

Run from the repository root with Python 3. This command overwrites `benchmarks/hrbp-retrieval/baseline-report.json` with the computed results.

```bash
python3 benchmarks/hrbp-retrieval/run_baseline.py
```

The terminal output reports `hit@1`, `hit@5`, mean reciprocal rank, and queries that fail at `hit@5`. The JSON report contains each query's expected-passage rank and returned passages. Compare the regenerated report with the checked-in baseline and [failure ledger](FAILURE-LEDGER.md); a query can pass at `hit@5` while the expected passage ranks below first place.

A retrieval hit does not mean a generated conclusion is correct. Production use additionally requires authorization, version checks, privacy controls, injection defenses, claim-level citation validation, and qualified human review.

The benchmark should grow only when a real failure class is identified. Add one intervention at a time and retain the before/after report.
