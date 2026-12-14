# H&M Product Recommendation

Fashion product recommendations built on the
[H&M Personalized Fashion Recommendations](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations)
dataset. The project is in early development.

## What's implemented

- **CSV to Parquet conversion** (`src/data/convert_to_parquet.py`): reads `articles.csv`,
  `transactions_train.csv` and `customers.csv` with explicit dtypes and writes them to
  `data/processed/` as Parquet files.
- **Exploratory data analysis** (`notebooks/01_H&MDataset_EDA.ipynb`): first look at the dataset.

## Setup

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Download the Kaggle files and place them in `data/raw/`:
   `articles.csv`, `customers.csv` and `transactions_train.csv`. The data is not included in this repository.

## Usage

Convert the raw CSVs to Parquet. Run from the repository root:

```bash
python -m src.data.convert_to_parquet
```

The Parquet files are written to `data/processed/`.
