import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.title("🌍 Climate Trend Analyzer Dashboard")

# -------------------------------
# 📁 FILE UPLOAD SECTION
# -------------------------------
st.sidebar.header("📂 Upload Dataset")

uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

# Load data function
@st.cache_data
def load_default_data():
    df = pd.read_csv("data/raw/climate.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df

# Decide which data to use
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ Custom dataset loaded successfully!")

    # Ensure Date column
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
    else:
        st.error("❌ Uploaded file must contain a 'Date' column")
        st.stop()
else:
    df = load_default_data()
    st.info("ℹ️ Using default dataset")

# -------------------------------
# 📅 FILTERS
# -------------------------------
st.sidebar.header("Filters")

start_date = st.sidebar.date_input("Start Date", df['Date'].min())
end_date = st.sidebar.date_input("End Date", df['Date'].max())

filtered_df = df[(df['Date'] >= str(start_date)) & (df['Date'] <= str(end_date))]

# -------------------------------
# 📊 OVERVIEW
# -------------------------------
st.subheader("📊 Dataset Overview")
st.write(filtered_df.head())

# -------------------------------
# 📈 GRAPH FUNCTION
# -------------------------------
def plot_graph(data, column, title):
    fig, ax = plt.subplots()
    ax.plot(data['Date'], data[column])
    ax.set_title(title)

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.locator_params(axis='x', nbins=8)

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)

# -------------------------------
# 🌡️ TEMPERATURE
# -------------------------------
if 'Temperature' in filtered_df.columns:
    st.subheader("🌡️ Temperature Trend")
    plot_graph(filtered_df, "Temperature", "Temperature Over Time")

# -------------------------------
# 🌧️ RAINFALL
# -------------------------------
if 'Rainfall' in filtered_df.columns:
    st.subheader("🌧️ Rainfall Trend")
    plot_graph(filtered_df, "Rainfall", "Rainfall Over Time")

# -------------------------------
# 🌍 CO2
# -------------------------------
if 'CO2' in filtered_df.columns:
    st.subheader("🌍 CO2 Trend")
    plot_graph(filtered_df, "CO2", "CO2 Over Time")

# -------------------------------
# 📌 CORRELATION
# -------------------------------
available_cols = [col for col in ['Temperature','Rainfall','CO2'] if col in filtered_df.columns]

if len(available_cols) >= 2:
    st.subheader("📌 Correlation")
    fig, ax = plt.subplots()
    sns.heatmap(filtered_df[available_cols].corr(), annot=True, ax=ax)
    st.pyplot(fig)

# -------------------------------
# 🚨 ANOMALY DETECTION
# -------------------------------
if 'Temperature' in filtered_df.columns:
    st.subheader("🚨 Anomalies")

    mean = filtered_df['Temperature'].mean()
    std = filtered_df['Temperature'].std()

    filtered_df['Anomaly'] = (filtered_df['Temperature'] - mean) > 2 * std

    anomalies = filtered_df[filtered_df['Anomaly']]

    st.write(anomalies[['Date','Temperature']])

# -------------------------------
# 🔮 FORECAST
# -------------------------------
if 'Temperature' in filtered_df.columns:
    st.subheader("🔮 Forecast")

    X = np.arange(len(filtered_df)).reshape(-1,1)
    y = filtered_df['Temperature']

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[len(filtered_df)+10]])
    pred = model.predict(future)

    st.write(f"📈 Predicted Temperature: {pred[0]:.2f} °C")
