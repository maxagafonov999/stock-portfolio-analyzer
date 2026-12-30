import numpy as np
import pandas as pd
import yfinance as yf


def load_data(tickers, period="1y", interval="1d"):
    df = yf.download(tickers=tickers, period=period, auto_adjust=True, interval=interval)
    return df


def validate_data(df):
    if df.empty:
        print("DataFrame is empty")
        return

    na_amount = df.isna().sum()
    if na_amount.any():
        print(f"Nans are detected: {na_amount} ")

    duplicated_amount = df.index.duplicated().sum()
    if duplicated_amount > 0:
        print(f"Duplicates are detected: {duplicated_amount} ")

    if (not na_amount.any()) and (duplicated_amount == 0):
        print("Data is valid!")


def save_data(data_frame, path):
    data_frame.to_csv(path, index=True)


def read_data(path):
    df = pd.read_csv(path, header=[0, 1], index_col=0, parse_dates=True)
    return df


def clean_data(data_frame):
    df = data_frame.copy()
    mask = ~df.index.duplicated(keep="first")
    return df[mask].sort_index()


def prepare_prices(data_frame):
    price = data_frame["Close"].copy()
    if price.isna().all().any():
        print("Error: an asset has no price data")
        return

    len1 = price.shape[0]
    price = price.dropna()

    len2 = price.shape[0]
    na_count = len1 - len2
    print(f"Rows removed: {na_count}")

    if len2 < 2:
        print("Error: insufficient price data")
        return

    if (price <= 0).any().any():
        print("Error: invalid price detected")
        return

    if not np.isfinite(price).all().all():
        print("Error: price is not finite!")
        return

    return price