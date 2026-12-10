import pandas as pd
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

article_dtypes = {
    "article_id": "int32",
    "product_code": "int32",
    "prod_name": "string",
    "product_type_no": "int32",
    "product_type_name": "string",
    "product_group_name": "string",
    "graphical_appearance_no": "int32",
    "graphical_appearance_name": "string",
    "colour_group_code": "int32",
    "colour_group_name": "string",
    "perceived_colour_value_id": "int32",
    "perceived_colour_value_name": "string",
    "perceived_colour_master_id": "int32",
    "perceived_colour_master_name": "string",
    "department_no": "int32",
    "department_name": "string",
    "index_code": "string",
    "index_name": "string",
    "index_group_no": "int32",
    "index_group_name": "string",
    "section_no": "int32",
    "section_name": "string",
    "garment_group_no": "int32",
    "garment_group_name": "string",
    "detail_desc": "string",
}

trans_dtypes = {
    "customer_id": "string[pyarrow]",
    "article_id": "int32",
    "price": "float32",
    "sales_channel_id": "int8",
}

cust_dtypes = {
    "customer_id": "string[pyarrow]",
    "FN": "float32",
    "Active": "float32",
    "club_member_status": "category",
    "fashion_news_frequency": "category",
    "age": "float32",
    "postal_code": "string[pyarrow]",
}

def convert_to_parquet(file_path=REPO_ROOT / "data/raw", processed_path=REPO_ROOT / "data/processed"): 
    art_df = pd.read_csv(file_path / "articles.csv", dtype = article_dtypes)
    trans_df = pd.read_csv(
        file_path / "transactions_train.csv",
        parse_dates=["t_dat"], 
        dtype=trans_dtypes
    )
    cust_df = pd.read_csv(file_path/"customers.csv", dtype=cust_dtypes)

    processed_path.mkdir(parents=True, exist_ok=True)

    art_df.to_parquet(processed_path / "articles.parquet")
    trans_df.to_parquet(processed_path / "transactions.parquet")
    cust_df.to_parquet(processed_path / "customers.parquet")

if __name__ == "__main__":
    convert_to_parquet()