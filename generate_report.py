

def generate_report(portfolio_metrics, stock_metrics, price, quantities):
    table = stock_metrics.to_html(
        float_format=lambda x: f"{x:.2f}",
        border=0
    )
    df_quantities = quantities.to_frame(name="Quantity")
    composition_table = df_quantities.to_html()

    total_return = portfolio_metrics["Total Return (%)"]
    total_profit = portfolio_metrics["Total Profit ($)"]

    return_color = "positive" if total_return >= 0 else "negative"
    profit_color = "positive" if total_profit >= 0 else "negative"

    css = """
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 40px;
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            color: #0f172a;
        }

        .container {
            max-width: 1500px;
            margin: auto;
        }

        header {
            background: #0f172a;
            color: white;
            padding: 32px;
            border-radius: 16px;
            margin-bottom: 32px;
        }

        h1 {
            font-size: 32px;
            margin: 0;
        }

        h2 {
            font-size: 22px;
            margin-top: 32px;
            margin-bottom: 20px;
        }

        .metrics {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 18px;
        }

        .card {
            background: white;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 3px 12px rgba(0, 0, 0, 0.04);
        }

        .label {
            color: #64748b;
            font-size: 14px;
            margin-bottom: 12px;
        }

        .value {
            font-size: 28px;
            font-weight: bold;
        }

        .positive {
            color: #16a34a;
        }

        .negative {
            color: #dc2626;
        }

        .table-container {
            background: white;
            padding: 24px;
            border-radius: 12px;
            overflow-x: auto;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
        }

        th, td {
            padding: 14px;
            text-align: center;
            border-bottom: 1px solid #e2e8f0;
        }

        thead th {
            background: #0f172a;
            color: white;
        }

        tbody tr:nth-child(even) {
            background: #f8fafc;
        }

        tbody tr:hover {
            background: #e2e8f0;
        }

        .charts {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 20px;
        }

        .chart {
            background: white;
            border-radius: 12px;
            padding: 18px;
            border: 1px solid #e2e8f0;
        }

        .chart img {
            width: 100%;
            height: auto;
            display: block;
        }

        footer {
            margin-top: 40px;
            text-align: center;
            color: #64748b;
            font-size: 13px;
        }

        @media (max-width: 1000px) {
            .charts {
                grid-template-columns: 1fr;
            }

            body {
                padding: 20px;
            }
        }
    """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Stock Portfolio Analysis</title>
        <style>{css}</style>
    </head>

    <body>
        <div class="container">

            <header>
                <h1>Stock Portfolio Analysis</h1>
                <p>Analysis period: {price.index[0].date()} — {price.index[-1].date()}</p>
            </header>

            <h2>Portfolio Summary</h2>

            <div class="metrics">

                <div class="card">
                    <div class="label">Initial Value</div>
                    <div class="value">
                        ${portfolio_metrics["Initial Value ($)"]:,.2f}
                    </div>
                </div>

                <div class="card">
                    <div class="label">Final Value</div>
                    <div class="value">
                        ${portfolio_metrics["Final Value ($)"]:,.2f}
                    </div>
                </div>

                <div class="card">
                    <div class="label">Total Return</div>
                    <div class="value {return_color}">
                        {total_return:+.2f}%
                    </div>
                </div>

                <div class="card">
                    <div class="label">Total Profit</div>
                    <div class="value {profit_color}">
                        {total_profit:+,.2f} $
                    </div>
                </div>

                <div class="card">
                    <div class="label">Mean Daily Return</div>
                    <div class="value">
                        {portfolio_metrics["Mean Daily Return (%)"]:.4f}%
                    </div>
                </div>

                <div class="card">
                    <div class="label">Daily Volatility</div>
                    <div class="value">
                        {portfolio_metrics["Daily Volatility (%)"]:.2f}%
                    </div>
                </div>

                <div class="card">
                    <div class="label">Annual Volatility</div>
                    <div class="value">
                        {portfolio_metrics["Annual Volatility (%)"]:.2f}%
                    </div>
                </div>

                <div class="card">
                    <div class="label">Maximum Drawdown</div>
                    <div class="value negative">
                        {portfolio_metrics["Maximum Drawdown (%)"]:.2f}%
                    </div>
                </div>

            </div>

            <h2>Portfolio Composition</h2>
            {composition_table}

            <h2>Stock Performance</h2>

            <div class="metrics">
                <div class="card">
                    <div class="label">Best Performing Stock</div>
                    <div class="value">
                        {stock_metrics["Total Return (%)"].idxmax()}
                    </div>
                </div>

                <div class="card">
                    <div class="label">Worst Performing Stock</div>
                    <div class="value">
                        {stock_metrics["Total Return (%)"].idxmin()}
                    </div>
                </div>
            </div>

            <br>

            <div class="table-container">
                {table}
            </div>

            <h2>Visual Analysis</h2>

            <div class="charts">

                <div class="chart">
                    <img src="figures/stock_prices.png"
                         alt="Stock prices">
                </div>

                <div class="chart">
                    <img src="figures/cumulative_returns.png"
                         alt="Cumulative returns">
                </div>

                <div class="chart">
                    <img src="figures/portfolio_value.png"
                         alt="Portfolio value">
                </div>

                <div class="chart">
                    <img src="figures/portfolio_returns.png"
                         alt="Portfolio returns">
                </div>

                <div class="chart">
                    <img src="figures/risk_return.png"
                         alt="Risk-return analysis">
                </div>

                <div class="chart">
                    <img src="figures/drawdown.png"
                         alt="Portfolio drawdown">
                </div>

            </div>

            <footer>
                Stock Portfolio Analyzer |
                Python · Pandas · NumPy · Matplotlib · yfinance
                <p>Historical analysis for educational purposes only.</p>
            </footer>

        </div>
    </body>
    </html>
    """

    with open("report.html", "w", encoding="utf-8") as file:
        file.write(html)