import matplotlib.pyplot as plt
import seaborn as sns
import os
import matplotlib.dates as mdates

def plot_trends(df):
    os.makedirs("outputs/graphs", exist_ok=True)

    # Temperature
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Temperature'])
    ax.set_title("Temperature Trend")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.locator_params(axis='x', nbins=8)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graphs/temp_trend.png")
    plt.close()

    # Rainfall
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Rainfall'])
    ax.set_title("Rainfall Trend")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.locator_params(axis='x', nbins=8)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graphs/rainfall_trend.png")
    plt.close()

    # CO2
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['CO2'])
    ax.set_title("CO2 Trend")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.locator_params(axis='x', nbins=8)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/graphs/co2_trend.png")
    plt.close()


def correlation_plot(df):
    os.makedirs("outputs/graphs", exist_ok=True)

    plt.figure()
    sns.heatmap(df[['Temperature','Rainfall','CO2']].corr(), annot=True)
    plt.title("Feature Correlation")
    plt.tight_layout()
    plt.savefig("outputs/graphs/correlation.png")
    plt.close()