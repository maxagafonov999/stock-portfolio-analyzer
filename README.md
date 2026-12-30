# Stock Portfolio Analyzer

A Python project for analyzing the historical performance and risk of a hypothetical stock portfolio. It downloads daily market data, cleans and aligns price series, calculates financial metrics, and generates charts and a standalone HTML report with local image assets.

The project was developed as a hands-on exercise in financial data analysis, data validation, vectorized calculations, visualization, modular Python code, and automated testing.

## Features

- Download approximately one year of daily adjusted prices and trading volume from Yahoo Finance.
- Save raw market data to CSV and provide a helper for reading it back.
- Detect missing values, duplicate dates, and invalid prices; align assets on common observation dates.
- Calculate absolute price changes, daily and cumulative returns, total returns, and volatility for individual stocks.
- Calculate hypothetical portfolio value, profit or loss, return, volatility, and maximum drawdown using fixed share quantities.
- Validate portfolio quantities and ticker alignment before calculating positions.
- Save six analytical charts and generate an HTML report with the analysis period, portfolio composition, and key metrics.
- Run 11 automated test functions on deterministic, synthetic data without accessing Yahoo Finance.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic and project organization |
| pandas | Time-series processing, data cleaning, alignment, and tables |
| NumPy | Numerical operations and validation |
| Matplotlib | Data visualization |
| yfinance | Historical market data retrieval |
| HTML / CSS | Report presentation |

## Project Structure

```text
stock-portfolio-analyzer/
├── data/
│   └── raw/                    # Downloaded CSV data (generated locally)
├── figures/                    # Generated PNG charts
├── main.py                     # Application entry point
├── data_loader.py              # Download, validate, save, read, and clean data
├── stock_analysis.py           # Individual asset metrics
├── portfolio_analysis.py       # Portfolio valuation and risk metrics
├── visualization.py            # Chart generation
├── generate_report.py          # HTML report generation
├── tests.py                    # Automated tests
├── report.html                 # Generated analytical report
├── requirements.txt            # Pinned Python dependencies
├── .gitignore
└── README.md
```

The `data/raw/` and `figures/` directories are created automatically when the program starts.

## Installation and Usage

### 1. Set up the environment

Clone or download the repository, open a terminal in its root directory, and create a virtual environment using a Python version compatible with the pinned dependencies in `requirements.txt`.

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On macOS or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

In PyCharm, select the project's virtual environment as the Python interpreter.

### 2. Configure the portfolio

The default example uses three US-listed stocks and hypothetical fixed quantities:

| Ticker | Company | Quantity |
| --- | --- | ---: |
| AAPL | Apple | 10 |
| MSFT | Microsoft | 5 |
| NVDA | NVIDIA | 20 |

To analyze a different portfolio, edit the `stocks` list and `stock_portfolio` Series inside `main()` in `main.py`:

```python
stocks = ["AAPL", "MSFT", "NVDA"]

stock_portfolio = pd.Series({
    "AAPL": 10,
    "MSFT": 5,
    "NVDA": 20
})
```

Each ticker in the prices table must have a corresponding quantity, including zero for an unheld asset. Quantities must be finite and non-negative, and at least one must be positive.

The `load_data()` function accepts a `period` and an `interval` argument. The default configuration is `period="1y"` and `interval="1d"`. The metrics and annualization assumptions are designed for daily data.

### 3. Run the analyzer

From the repository root, run:

```powershell
.venv\Scripts\python.exe main.py
```

On macOS/Linux, use `.venv/bin/python main.py`. An internet connection is required to download fresh quotations.

Close each Matplotlib window to continue generating the remaining charts. After execution completes, open `report.html` in a browser. Keep the report and its `figures/` directory together so the embedded images load correctly.

## Methodology

The analysis uses adjusted daily closing prices returned by `yfinance` with `auto_adjust=True`. Rows with missing closing prices are removed rather than filled with zeros. Duplicate dates are removed and prices are ordered chronologically.

Let `P(i,t)` denote the adjusted price of asset `i` on date `t`, `q(i)` its fixed quantity, and `V(t)` the modeled portfolio value.

| Metric | Definition |
| --- | --- |
| Absolute price change | `P(i,t) - P(i,t-1)` |
| Daily return (%) | `100 × (P(i,t) / P(i,t-1) - 1)` |
| Total return (%) | `100 × (P(i,T) / P(i,0) - 1)` |
| Cumulative return (%) | `100 × (P(i,t) / P(i,0) - 1)` |
| Mean daily return (%) | Arithmetic mean of observed daily returns |
| Daily volatility (%) | Sample standard deviation of daily returns (`ddof=1`) |
| Annualized volatility (%) | Daily volatility × `sqrt(252)` |
| Position value | `q(i) × P(i,t)` |
| Portfolio value | `V(t) = Σ q(i) × P(i,t)` |
| Portfolio profit / loss | `V(T) - V(0)` |
| Portfolio daily return (%) | `100 × (V(t) / V(t-1) - 1)` |
| Portfolio total return (%) | `100 × (V(T) / V(0) - 1)` |
| Drawdown (%) | `100 × (V(t) / running_max(V)(t) - 1)` |
| Maximum drawdown (%) | Minimum drawdown observed over the analysis period |

The first daily return is undefined because no preceding observation exists. It is excluded from summary statistics. Best and worst assets are selected by total return, while the best and worst trading observations for each asset are selected by daily return.

Volatility is calculated in percentage units. Annualization uses the conventional approximation of 252 trading days per year; it is an estimate, not a forecast. Total return is measured over the selected period and is not annualized.

## Example Results

The analyzer produces six charts. The following previews use the repository's generated chart files. Results change when the analysis period, portfolio composition, or market data changes.

### Cumulative Returns

![Cumulative returns of individual stocks](figures/cumulative_returns.png)

Compares asset performance relative to each asset's starting adjusted price.

### Portfolio Value

![Historical modeled portfolio value](figures/portfolio_value.png)

Shows the modeled portfolio value and its initial value as a reference.

### Risk–Return Analysis

![Risk-return scatter plot](figures/risk_return.png)

Compares annualized volatility with total return over the selected period for each asset and the portfolio.

### Portfolio Drawdown

![Historical portfolio drawdown](figures/drawdown.png)

Shows the decline below the running portfolio peak, including the maximum observed drawdown.

The remaining charts, `stock_prices.png` and `portfolio_returns.png`, show adjusted price history and the distribution of portfolio daily returns, respectively. All six are included in the generated HTML report.

## Testing

Run the test suite independently from the application:

```powershell
.venv\Scripts\python.exe tests.py
```

On macOS/Linux, use `.venv/bin/python tests.py`.

Tests cover:

- Total and daily return calculations, including positive, negative, and zero returns.
- Daily and annualized volatility.
- Position and portfolio valuation.
- Maximum drawdown and portfolio summary metrics.
- Invalid portfolio inputs, including mismatched or duplicate tickers, negative quantities, missing values, infinities, and an empty portfolio.
- Duplicate-date removal, missing price handling, and rejection of zero, negative, and infinite prices.

All 11 test functions passed during development. The tests use synthetic data and do not require a network connection. The current lightweight runner prints a pass/fail summary; check that it reports `Tests passed: 11/11`. Passing these tests does not establish correctness for all possible inputs.

## Limitations

- This is a historical, educational analysis, not a forecasting or trading system.
- Adjusted prices account for corporate actions according to the data provider. Multiplying adjusted historical prices by fixed quantities produces an illustrative adjusted-price portfolio series, not an actual brokerage account balance or cash-flow simulation.
- The model assumes fixed quantities and does not simulate purchases, sales, rebalancing, dividends as separate cash flows, fees, or taxes.
- Portfolio calculations assume assets quoted in the same currency (USD in the default configuration).
- Removing incomplete rows can create gaps: returns between adjacent retained observations may span more than one trading day. This can affect daily statistics and the annualization estimate. At least two valid return observations are needed for sample volatility.
- The risk–return chart compares period return with annualized volatility; their horizons are not necessarily identical if the period is changed.
- Downloaded data quality, availability, and adjustments depend on Yahoo Finance and yfinance. A CSV reader is available, but automatic offline fallback is not part of the current main workflow.

The project is intended for educational purposes only and does not provide investment recommendations.
