# H&M Product Recommendation

A two-stage fashion recommendation system built on the
[H&M Personalized Fashion Recommendations](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations)
dataset.

1. **Retrieval:** embedding-based candidate generation (CLIP image/text embeddings,
   FAISS nearest-neighbour search) narrows the catalogue to a few hundred candidates per customer.
2. **Ranking:** a second-stage model re-ranks those candidates.

The system is evaluated offline with recall@k and NDCG@k, and the recommendations are
served behind an API.

## Baselines

Every new model is compared against the same evaluation harness using:

- **Popularity:** recommend the most-purchased items in the training period.
- **Pure CLIP:** retrieve by CLIP similarity alone, without fine-tuning or ranking.

## Project structure

```
data/raw/          Original Kaggle files. Never modified, not committed.
data/processed/    Cleaned Parquet files produced by src/data/. Not committed.
notebooks/         Exploration only (01_eda.ipynb, ...). No logic other code depends on.
src/data/          Loading, cleaning, dtype optimisation, time-based train/test splits.
src/embeddings/    CLIP image/text embeddings and fine-tuning.
src/retrieval/     FAISS index building and nearest-neighbour search.
src/ranking/       Second-stage re-ranking model.
src/eval/          Metrics (recall@k, NDCG@k) and the evaluation harness.
src/serving/       API that serves recommendations.
tests/             Pytest tests mirroring src/.
configs/           Run configuration (seeds, paths, hyperparameters).
docs/ai_log.md     Log of AI suggestions that were wrong and how they were caught.
```

## Rules

- **No data leakage.** Splits are by time: train on earlier transactions, test on later ones.
  Test-period data is never used for features, embeddings or fine-tuning.
- **Every metric change needs a test.** Metric code in `src/eval/` has unit tests with
  small hand-computed examples.
- **Baselines first.** New models are compared against the popularity and pure-CLIP baselines.
- **Reproducibility.** Seeds are set, and config comes from files or CLI args, not hard-coded constants.
- **Notebooks hold no logic.** Reusable code lives in `src/` and is imported.
- Public functions are small and typed.

## Setup

```bash
pip install -r requirements.txt
```

Place the Kaggle files in `data/raw/`. They are not included in the repository.

## Commands

```bash
pytest                        # run tests
ruff check . && ruff format . # lint and format
```

## Status

Project skeleton only. No pipeline code has been written yet.

<!-- TODO(agent): Add the data-download steps, the config file format, and the API
usage once those components exist. -->
