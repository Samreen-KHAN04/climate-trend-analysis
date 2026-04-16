import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.title("🌍 Climate Trend Analyzer Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("data/raw/climate.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# Sidebar
st.sidebar.header("Filters")
start_date = st.sidebar.date_input("Start Date", df['Date'].min())
end_date = st.sidebar.date_input("End Date", df['Date'].max())

filtered_df = df[(df['Date'] >= str(start_date)) & (df['Date'] <= str(end_date))]

# Overview
st.subheader("📊 Dataset Overview")
st.write(filtered_df.head())

# Function for clean plots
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

# Graphs
st.subheader("🌡️ Temperature Trend")
plot_graph(filtered_df, "Temperature", "Temperature Over Time")

st.subheader("🌧️ Rainfall Trend")
plot_graph(filtered_df, "Rainfall", "Rainfall Over Time")

st.subheader("🌍 CO2 Trend")
plot_graph(filtered_df, "CO2", "CO2 Over Time")

# Correlation
st.subheader("📌 Correlation")
fig, ax = plt.subplots()
sns.heatmap(filtered_df[['Temperature','Rainfall','CO2']].corr(), annot=True, ax=ax)
st.pyplot(fig)

# Anomalies
st.subheader("🚨 Anomalies")

mean = filtered_df['Temperature'].mean()
std = filtered_df['Temperature'].std()
filtered_df['Anomaly'] = (filtered_df['Temperature'] - mean) > 2 * std

st.write(filtered_df[filtered_df['Anomaly']][['Date','Temperature','Rainfall']])

# Forecast
st.subheader("🔮 Forecast")

X = np.arange(len(filtered_df)).reshape(-1,1)
y = filtered_df['Temperature']

model = LinearRegression()
model.fit(X, y)

future = np.array([[len(filtered_df)+10]])
pred = model.predict(future)

st.write(f"Predicted Temperature: {pred[0]:.2f} °C")