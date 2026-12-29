import pandas as pd

#Gets test week and returns articles of clothing bought from each customer for that week
def get_ground_truth(test : pd.DataFrame):
    return test.groupby("customer_id")["article_id"].agg(set).to_dict()

#score prediction for single customer (helper method)
def ap_at_k(actual : set, preds : list, k : int = 12):
    score = 0.0
    hits = 0
    for i, pred in enumerate(preds[:k], start=1):
        if pred in actual:
            hits += 1
            score += hits/i
    return score/min(len(actual), k)

#for each customer calculate total score
def map_at_k(ground_truth : dict, predictions: dict, k : int = 12):
    score = 0
    for cust, actual in ground_truth.items():
        score += ap_at_k(actual, predictions.get(cust, []), k)
    return score/len(ground_truth)

#split train and test sets
def split_dataset(dataset: pd.DataFrame, week_start: pd.Timestamp):
    week_end = week_start + pd.Timedelta(days=7)
    if week_end > dataset["t_dat"].max() + pd.Timedelta(days=1):
        raise ValueError(f"Not enough data for a full week starting {week_start.date()}")
    train = dataset[dataset["t_dat"] < week_start]
    test = dataset[(dataset["t_dat"] >= week_start) & (dataset["t_dat"] < week_end)]
    return train, test