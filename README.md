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
    pip install pandas sqlalchemy psycopg2-binary
    python load_data.py

## Findings so far (day 1)
- Dataset: 5000 comments, columns `text`, `label`.
- 73 exact duplicate rows (4927 unique texts), labels consistent within duplicates.
- Many comments look templated; possible synthetic data. To be verified.
- The old README claimed accuracy ~1.00. Reason is not yet confirmed.