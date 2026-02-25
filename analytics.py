def total_closed_revenue(deals_df):
    closed = deals_df[deals_df["stage"] == "Closed Won"]
    return closed["deal_value"].sum()

def pipeline_value(deals_df):
    return deals_df["deal_value"].sum()

def revenue_by_sector(deals_df):
    return deals_df.groupby("sector")["deal_value"].sum().sort_values(ascending=False)

def delayed_projects(work_df):
    return work_df[work_df["status"] == "Delayed"]