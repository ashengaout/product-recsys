#baseline using most popular items from the week
def recent_popular_baseline(train : pd.DataFrame, customers : list, days : int = 7, k : int = 12):
    top_k_items = get_popular_items(train, days, k)
    return dict.fromkeys(customers, top_k_items)

#repurchase baseline 
def repurchase_baseline(train : pd.DataFrame, customers: list, days : int = 30, k : int = 12):
    window_start = train["t_dat"].max() - pd.Timedelta(days=days)
    recent = train[train["t_dat"] > window_start].sort_values("t_dat", ascending=False)
    recent_dedup = drop_duplicate_transactions(recent, ["customer_id", "article_id"])
    repurchase_dict = recent_dedup.groupby("customer_id")["article_id"].agg(list).to_dict()

    pop_items = get_popular_items(train, days=7 , k=k*2)

    for customer in customers:
        pred_list = repurchase_dict.get(customer, [])
        repurchase_dict[customer] = list(dict.fromkeys(pred_list + pop_items))[:k]
    return repurchase_dict
        
def get_popular_items(train : pd.DataFrame, days : int = 7, k : int = 12):
    window_start = train["t_dat"].max() - pd.Timedelta(days=days)
    trans_by_art = train[train["t_dat"] > window_start].groupby("article_id").size()
    return trans_by_art.nlargest(k).index.tolist()