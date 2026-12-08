# AGENTS.md

Guidance for AI coding agents (and humans) working in this repo.

## Project goal
A two-stage fashion recommendation system built on the H&M Personalized Fashion
Recommendations dataset: embedding-based candidate retrieval, followed by a
ranking stage, evaluated offline and served behind an API.

## Repo layout
- `data/raw/`        Original Kaggle files. Never modified. Not committed.
- `data/processed/`  Cleaned Parquet files produced by `src/data/`. Not committed.
- `notebooks/`       Exploration only (numbered: `01_eda.ipynb`, ...). No logic
                     other code depends on.
- `src/data/`        Loading, cleaning, dtype optimization, train/test splits.
- `src/embeddings/`  Image/text embedding generation (CLIP) and fine-tuning.
- `src/retrieval/`   FAISS index building and nearest-neighbor search.
- `src/ranking/`     Second-stage re-ranking model.
- `src/eval/`        Metrics (recall@k, NDCG@k) and the evaluation harness.
- `src/serving/`     API that serves recommendations.
- `tests/`           Pytest tests mirroring `src/`.
- `docs/ai_log.md`   Log of AI suggestions that were wrong and how they were caught.

## Rules
1. **No data leakage.** Splits are by time: train on earlier transactions, test
   on later ones. Never use test-period data for features, embeddings or
   fine-tuning.
2. **Every metric change needs a test.** Metric code in `src/eval/` must have
   unit tests with small hand-computed examples.
3. **Baselines first.** Any new model is compared against the popularity and
   pure-CLIP baselines using the same evaluation harness.
4. **Reproducibility.** Set random seeds; pass config through files or CLI args,
   not hard-coded constants.
5. **Notebooks don't hold logic.** Reusable code moves into `src/` and is imported.
6. Keep functions small and typed (type hints on public functions).

## Commands
- Install: `pip install -r requirements.txt`
- Tests: `pytest`
- Lint/format: `ruff check . && ruff format .`

## When unsure
Ask, or leave a `TODO(agent):` comment explaining the assumption made.
