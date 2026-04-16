from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_temp(df):
    X = np.arange(len(df)).reshape(-1,1)
    y = df['Temperature']

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[len(df)+10]])
    pred = model.predict(future)

    print("Future prediction:", pred)