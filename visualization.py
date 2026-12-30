import matplotlib.pyplot as plt
from stock_analysis import (
    calculate_cumulative_returns,
    calculate_daily_returns,
)

from portfolio_analysis import calculate_drawdown


def plot_stock_prices(price):
    plt.figure(figsize=(12, 6))

    for ticker in price.columns:
        plt.plot(price.index, price[ticker], label=ticker)

    plt.title("Stock prices")
    plt.xlabel("Date")
    plt.ylabel("Adjusted Price($)")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/stock_prices.png", dpi=150)
    plt.show()


def plot_cumulative_returns(price):
    cr = calculate_cumulative_returns(price)
    plt.figure(figsize=(12, 6))
    for ticker in cr.columns:
        plt.plot(cr.index, cr[ticker], label=ticker)

    plt.title("Cumulative Returns")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return (%)")
    plt.axhline(y=0, color="gray", linestyle="--")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/cumulative_returns.png", dpi=150)

    plt.show()


def plot_portfolio_value(portfolio_values):
    plt.figure(figsize=(12, 6))

    plt.plot(portfolio_values.index, portfolio_values, label="Portfolio Value")
    plt.axhline(y=portfolio_values.iloc[0], color="gray", linestyle="--", label="Initial Value")
    plt.title("Portfolio Value Over Time")
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value ($)")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/portfolio_value.png", dpi=150)

    plt.show()


def plot_portfolio_returns(portfolio_values):
    plt.figure(figsize=(12, 6))
    portfolio_daily_returns = calculate_daily_returns(portfolio_values).dropna()

    plt.hist(portfolio_daily_returns, bins=30, color="steelblue", edgecolor="black", alpha=0.7)
    plt.axvline(x=0, color="grey", linestyle="--", label="Zero Return")
    plt.axvline(x=portfolio_daily_returns.mean(), color="red", linestyle="--", label="Mean Return")

    plt.title("Portfolio Daily Returns Distribution")
    plt.xlabel("Daily Returns (%)")
    plt.ylabel("Frequency")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/portfolio_returns.png", dpi=150)

    plt.show()


def plot_risk_return(stock_metrics, portfolio_metrics):
    plt.figure(figsize=(12, 6))
    x = stock_metrics["Annual Volatility (%)"]
    y = stock_metrics["Total Return (%)"]

    portfolio_x = portfolio_metrics["Annual Volatility (%)"]
    portfolio_y = portfolio_metrics["Total Return (%)"]

    plt.scatter(portfolio_x, portfolio_y,
                color="red", marker="D", s=100)

    plt.annotate("Portfolio", (portfolio_x, portfolio_y),
                 xytext=(5, 5), textcoords="offset points")

    plt.scatter(x, y)

    for ticker in stock_metrics.index:
        plt.annotate(ticker, (x[ticker], y[ticker]),
                     xytext=(5, 5), textcoords="offset points")

    plt.axhline(y=0, color="grey", linestyle="--", label="Zero Return")
    plt.title("Risk-Return Analysis")
    plt.xlabel("Annual Volatility (%)")
    plt.ylabel("Total Return (%)")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/risk_return.png", dpi=150)

    plt.show()


def plot_drawdown(portfolio_values):
    drawdown = calculate_drawdown(portfolio_values)
    plt.figure(figsize=(12, 6))

    plt.plot(drawdown.index, drawdown, color="red",
             linewidth=1, label="Drawdown")

    plt.fill_between(drawdown.index, drawdown, 0, color="red", alpha=0.2)
    plt.axhline(y=drawdown.min(), color="grey", linestyle="--", label="Minimal Drawdown")
    plt.title("Portfolio Drawdown")
    plt.xlabel("Date")
    plt.ylabel("Drawdown (%)")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/drawdown.png", dpi=150)

    plt.show()