import pandas as pd

#code for dropping duplicates
def drop_duplicate_transactions(transaction_df, subset=["t_dat", "customer_id", "article_id"]):
    return transaction_df.drop_duplicates(subset)
