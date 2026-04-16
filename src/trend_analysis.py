import numpy as np

def compute_trend(df):
    x = np.arange(len(df))
    y = df['Temperature']

    coeff = np.polyfit(x, y, 1)
    print("Trend slope:", coeff[0])