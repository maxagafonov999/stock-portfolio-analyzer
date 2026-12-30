import pandas as pd
import numpy as np


def calculate_price_changes(price):
    price_changes = price - price.shift(1)
    return price_changes


def calculate_daily_returns(price):
    daily_returns = (price / price.shift(1) - 1) * 100
    return daily_returns


def calculate_total_returns(price):
    r_total = (price.iloc[-1] / price.iloc[0] - 1) * 100
    return r_total


def calculate_mean_daily_returns(daily_returns):
    r_mean = daily_returns.mean()
    return r_mean


def calculate_best_worst_days(daily_returns):
    data_frame = pd.DataFrame({
        "Best return(%)": daily_returns.max(),
        "Best date": daily_returns.idxmax(),
        "Worst return(%)": daily_returns.min(),
        "Worst date": daily_returns.idxmin()
    })
    return data_frame


def calculate_daily_volatility(daily_returns):
    return daily_returns.std()


def calculate_annual_volatility(daily_returns):
    return calculate_daily_volatility(daily_returns) * np.sqrt(252)


def calculate_cumulative_returns(price):
    return (price / price.iloc[0] - 1) * 100


def calculate_stock_metrics(price):
    daily_returns = calculate_daily_returns(price)
    data_frame = pd.DataFrame({
        "Total Return (%)": calculate_total_returns(price),
        "Mean Daily return (%)": calculate_mean_daily_returns(daily_returns),
        "Daily Volatility (%)": calculate_daily_volatility(daily_returns),
        "Annual Volatility (%)": calculate_annual_volatility(daily_returns)

    })
    data_frame = pd.concat([data_frame, calculate_best_worst_days(daily_returns)], axis=1)
    return data_frame
