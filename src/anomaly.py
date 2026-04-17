from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    if len(df) < 10:
        return df.iloc[0:0]  # empty dataframe

    model = IsolationForest(contamination=0.05, random_state=42)

    df['anomaly'] = model.fit_predict(df[['amount']])
    return df[df['anomaly'] == -1]