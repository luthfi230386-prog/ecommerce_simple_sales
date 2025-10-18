"""Runnable script version of the notebook analysis (uses sample_ecommerce.csv by default)."""
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt

DATA_PATH = "data/sample_ecommerce.csv"

def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=['InvoiceDate'])
    return df

def preprocess(df):
    df = df.copy()
    df.dropna(subset=['CustomerID'], inplace=True)
    df = df[df['Quantity']>0]
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    return df

def basic_stats(df):
    print("Total records:", len(df))
    print("Unique customers:", df['CustomerID'].nunique())
    print("Total revenue:", df['TotalPrice'].sum())

def main():
    df = load_data()
    df = preprocess(df)
    basic_stats(df)
    # Example simple plot
    monthly = df.set_index('InvoiceDate').resample('M')['TotalPrice'].sum()
    monthly.plot(title="Monthly Revenue (sample)")
    plt.tight_layout()
    plt.savefig("visuals/monthly_revenue.png")
    print("Saved visuals/monthly_revenue.png")

if __name__ == '__main__':
    main()