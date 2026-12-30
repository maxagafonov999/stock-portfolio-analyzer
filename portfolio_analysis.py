import numpy as np
from stock_analysis import calculate_total_returns, calculate_daily_returns,calculate_mean_daily_returns, \
    calculate_daily_volatility, calculate_annual_volatility


def calculate_position_values(price, quantities):
    price_tickers = set(price.columns)
    quantity_tickers = set(quantities.index)
    if price_tickers != quantity_tickers:
        print("Price and quantity tickers are not matched!")
        return None

    if (quantities < 0).any():
        print("Quantity: below zero")
        return None

    if (quantities == 0).all():
        print("Empty portfolio!")
        return None

    if not (np.isfinite(quantities)).all():
        print("Error: non-finite quantity detected!")
        return None

    if (quantities.index.duplicated()).any():
        print("Tickers duplicates were detected!")
        return None

    return price * quantities


def calculate_portfolio_value(position_value):
    return position_value.sum(axis=1)


def calculate_drawdown(portfolio_values):
    return (portfolio_values / portfolio_values.cummax() - 1) * 100


def calculate_max_drawdown(portfolio_values):
    return calculate_drawdown(portfolio_values).min()


def calculate_portfolio_metrics(portfolio_values):
    r_total = calculate_total_returns(portfolio_values)
    r_daily = calculate_daily_returns(portfolio_values)
    metrics = {
        "Initial Value ($)": float(portfolio_values.iloc[0]),
        "Final Value ($)": float(portfolio_values.iloc[-1]),
        "Total Profit ($)": float(portfolio_values.iloc[-1] - portfolio_values.iloc[0]),
        "Total Return (%)": float(r_total),
        "Mean Daily Return (%)": float(calculate_mean_daily_returns(r_daily)),
        "Daily Volatility (%)": float(calculate_daily_volatility(r_daily)),
        "Annual Volatility (%)": float(calculate_annual_volatility(r_daily)),
        "Maximum Drawdown (%)": float(calculate_max_drawdown(portfolio_values))
    }
    return metrics
