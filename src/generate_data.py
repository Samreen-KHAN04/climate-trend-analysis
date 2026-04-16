import pandas as pd
import numpy as np
import os

os.makedirs("data/raw", exist_ok=True)

dates = pd.date_range(start="2025-01-01", periods=365)

season = 10 * np.sin(np.linspace(0, 3 * np.pi, 365))

temperature = 25 + season + np.linspace(0, 2, 365) + np.random.randn(365)

rainfall = np.abs(50 + 20 * np.sin(np.linspace(0, 4 * np.pi, 365)) + np.random.randn(365)*10)

co2 = 370 + np.linspace(0, 10, 365) + np.random.randn(365)

# Add anomalies
temperature[50] += 10
rainfall[120] += 100

df = pd.DataFrame({
    "Date": dates,
    "Temperature": temperature,
    "Rainfall": rainfall,
    "CO2": co2
})

df.to_csv("data/raw/climate.csv", index=False)

print("✅ Dataset created successfully!")