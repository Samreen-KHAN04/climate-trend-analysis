def detect_anomalies(df):
    for col in ['Temperature', 'Rainfall']:
        mean = df[col].mean()
        std = df[col].std()
        df[f'{col}_Anomaly'] = (df[col] - mean) > 2 * std

    anomalies = df[(df['Temperature_Anomaly']) | (df['Rainfall_Anomaly'])]

    print("\n🚨 Detected Anomalies:\n")
    print(anomalies[['Date', 'Temperature', 'Rainfall']])