import pandas as pd

def classify_expense(category):
    if category in ["Food", "Entertainment", "Shopping"]:
        return "Lifestyle"
    elif category in ["Bills", "Transport"]:
        return "Essential"
    elif category in ["Gym", "Gym Membership", "Supplements", "Equipment"]:
        return "Health"
    else:
        return "Other"

def preprocess(df):
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    # 🔥 NEW FEATURE
    df['type'] = df['category'].apply(classify_expense)

    return df