def category_summary(df):
    return df.groupby("category")["amount"].sum()

def monthly_trend(df):
    return df.groupby("month")["amount"].sum()

# 🔥 NEW
def type_summary(df):
    return df.groupby("type")["amount"].sum()