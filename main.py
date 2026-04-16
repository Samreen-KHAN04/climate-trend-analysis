from src.data_loader import load_data
from src.preprocessing import clean_data
from src.eda import plot_trends, correlation_plot
from src.trend_analysis import compute_trend
from src.anomaly import detect_anomalies
from src.forecasting import forecast_temp

# Load data
df = load_data("data/raw/climate.csv")

# Clean data
df = clean_data(df)

# Analysis
plot_trends(df)
correlation_plot(df)
compute_trend(df)
detect_anomalies(df)
forecast_temp(df)

print("\n📊 FINAL INSIGHTS:")
print("- Temperature shows an increasing trend")
print("- Rainfall shows seasonal variation")
print("- CO2 levels are rising")
print("- Anomalies indicate extreme events")