# Spoiler Detector v3 (Russian movie comments)

Rebuilding my earlier spoiler-detection project from scratch, step by step,
with honest evaluation, a Hugging Face model, an API and monitoring.

## Goal
Classify a Russian movie comment as `spoiler` or `no_spoiler`.

## Plan
1. Data in PostgreSQL + exploration with SQL  <- in progress
2. Honest evaluation (cross-validation, confidence intervals, leakage checks)
3. Baseline vs fine-tuned Hugging Face model
4. FastAPI + Docker deployment
5. Logging and monitoring
6. One improvement iteration with before/after numbers

## Setup
    docker compose up -d
    python -m venv .venv && source .venv/bin/activate
    pip install pandas sqlalchemy psycopg2-binary scikit-learn 
    python load_data.py

## Findings so far (day 1)
- Dataset: 5000 comments, columns `text`, `label`.
- 73 exact duplicate rows (4927 unique texts), labels consistent within duplicates.
- Many comments look templated; possible synthetic data. To be verified.
- The old README claimed accuracy ~1.00. Reason is not yet confirmed.

## Second day 
## Case experiment: why accuracy ~100% was misleading
- Dataset (5000 comments) is built from a small set of template sentences.
- Many words appear in only one class with identical counts (e.g. 271 / 271).
- 5-fold CV accuracy: XX%. Accuracy on my handwritten hard set: 50%.
- Conclusion: the model learns template words, not what a spoiler is.
- Next: move to a more realistic dataset and keep this hard set for testing.

- 5-fold CV accuracy: 100% (all folds).
- Accuracy on my 6 handwritten hard examples: 50% (3/6; 95% CI roughly 19-81%, too few examples, to be expanded to 40+).
- All 3 errors match marker words found with SQL ("понравилась", "оказалось", "главный герой").


## So now I decided to take another dataset becuase this dataset isn't realistic
## See you :) 