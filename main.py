import sys
import pandas as pd
from pathlib import Path

from data_loader import (load_data,
                         validate_data,
                         save_data,
                         clean_data,
                         prepare_prices
                         )
from portfolio_analysis import (
    calculate_position_values,
    calculate_portfolio_value,
    calculate_portfolio_metrics
)
from visualization import (
    plot_portfolio_value,
    plot_portfolio_returns,
    plot_risk_return,
    plot_drawdown,
    plot_stock_prices,
    plot_cumulative_returns
)
from stock_analysis import calculate_stock_metrics
from generate_report import generate_report

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)


def main():
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("figures").mkdir(parents=True, exist_ok=True)

    stocks = ["AAPL", "MSFT", "NVDA"]
    df = load_data(stocks)

    if df.empty:
        print("Error: DataFrame is empty!")
        sys.exit(1)

    save_data(df, "data/raw/stock_prices.csv")
    validate_data(df)
    cleaned_df = clean_data(df)
    prices = prepare_prices(cleaned_df)

    if prices is None:
        print("Error! Price is unknown!")
        sys.exit(1)

    stock_portfolio = pd.Series({
        "AAPL": 10,
        "MSFT": 5,
        "NVDA": 20
    })

    portfolio_position = calculate_position_values(prices, stock_portfolio)

    if portfolio_position is None:
        print("Error: price and quantity tickers are not equals!")
        sys.exit(1)

    portfolio_value = calculate_portfolio_value(portfolio_position)
    stock_metric = calculate_stock_metrics(prices)
    portfolio_metric = calculate_portfolio_metrics(portfolio_value)

    plot_portfolio_value(portfolio_value)
    plot_portfolio_returns(portfolio_value)

    plot_stock_prices(prices)
    plot_cumulative_returns(prices)

    plot_risk_return(stock_metric, portfolio_metric)
    plot_drawdown(portfolio_value)

    generate_report(portfolio_metric, stock_metric, prices, stock_portfolio)

    print("Everything is alright!")


if __name__ == "__main__":
    main()