import numpy as np
import pandas as pd

from stock_analysis import (
    calculate_total_returns,
    calculate_daily_returns,
    calculate_daily_volatility,
    calculate_annual_volatility
)

from portfolio_analysis import (
    calculate_position_values,
    calculate_portfolio_value,
    calculate_max_drawdown,
    calculate_portfolio_metrics
)

from data_loader import clean_data, prepare_prices


def test_total_returns():
    cases = [
        ([100, 110, 125], 25),
        ([100, 80, 75], -25),
        ([100, 120, 100], 0),
        ([100, 115, 130], 30)
    ]

    for values, expected in cases:
        result = calculate_total_returns(pd.Series(values))
        assert np.isclose(result, expected)


def test_daily_returns():
    prices = pd.Series([100, 110, 99])

    result = calculate_daily_returns(prices)
    expected = [np.nan, 10, -10]

    assert np.allclose(result, expected, equal_nan=True)


def test_volatility():
    returns = pd.Series([np.nan, -2, 0, 2])

    assert np.isclose(
        calculate_daily_volatility(returns), 2
    )

    assert np.isclose(
        calculate_annual_volatility(returns),
        31.7490157328
    )


def test_position_values():
    prices = pd.DataFrame({
        "AAPL": [100, 110],
        "MSFT": [200, 220],
        "NVDA": [150, 160]
    })

    quantities = pd.Series({
        "AAPL": 10,
        "MSFT": 5,
        "NVDA": 20
    })

    result = calculate_position_values(prices, quantities)

    expected = [
        [1000, 1000, 3000],
        [1100, 1100, 3200]
    ]

    assert np.allclose(result, expected)


def test_invalid_quantities():
    prices = pd.DataFrame({
        "AAPL": [100, 110],
        "MSFT": [200, 220],
        "NVDA": [150, 160]
    })

    cases = [
        pd.Series({"AAPL": 10, "MSFT": 5}),
        pd.Series({"AAPL": 10, "MSFT": -5, "NVDA": 20}),
        pd.Series({"AAPL": 10, "MSFT": np.nan, "NVDA": 20}),
        pd.Series({"AAPL": 0, "MSFT": 0, "NVDA": 0}),
        pd.Series({"AAPL": 10, "MSFT": np.inf, "NVDA": 20}),
        pd.Series(
            [10, 5, 20, 15],
            index=["AAPL", "MSFT", "NVDA", "AAPL"]
        )
    ]

    for quantities in cases:
        assert calculate_position_values(
            prices, quantities
        ) is None


def test_portfolio_value():
    positions = pd.DataFrame({
        "AAPL": [1000, 1100],
        "MSFT": [1000, 1100],
        "NVDA": [3000, 3200]
    })

    result = calculate_portfolio_value(positions)

    assert np.allclose(result, [5000, 5400])


def test_max_drawdown():
    values = pd.Series([100, 120, 90, 108, 130])

    assert np.isclose(
        calculate_max_drawdown(values), -25
    )


def test_portfolio_metrics():
    values = pd.Series([5000, 6000, 4500, 6500])

    metrics = calculate_portfolio_metrics(values)

    assert np.isclose(metrics["Initial Value ($)"], 5000)
    assert np.isclose(metrics["Final Value ($)"], 6500)
    assert np.isclose(metrics["Total Profit ($)"], 1500)
    assert np.isclose(metrics["Total Return (%)"], 30)
    assert np.isclose(metrics["Maximum Drawdown (%)"], -25)


def test_clean_data():
    df = pd.DataFrame(
        {"AAPL": [110, 100, 105, 107]},
        index=pd.to_datetime([
            "2025-01-03",
            "2025-01-01",
            "2025-01-02",
            "2025-01-02"
        ])
    )

    result = clean_data(df)

    assert len(result) == 3
    assert not result.index.duplicated().any()
    assert result.index.is_monotonic_increasing
    assert np.allclose(result["AAPL"], [100, 105, 110])


def test_prepare_prices():
    df = pd.DataFrame({
        ("Close", "AAPL"): [100, 105, np.nan, 110],
        ("Close", "MSFT"): [200, 205, 210, 220]
    })

    result = prepare_prices(df)

    assert result.shape == (3, 2)
    assert not result.isna().any().any()


def test_invalid_prices():
    for invalid_price in [0, -10, np.inf]:
        df = pd.DataFrame({
            ("Close", "AAPL"): [100, invalid_price, 110],
            ("Close", "MSFT"): [200, 205, 210]
        })

        assert prepare_prices(df) is None


if __name__ == "__main__":
    tests = [
        test_total_returns,
        test_daily_returns,
        test_volatility,
        test_position_values,
        test_invalid_quantities,
        test_portfolio_value,
        test_max_drawdown,
        test_portfolio_metrics,
        test_clean_data,
        test_prepare_prices,
        test_invalid_prices
    ]

    passed = 0

    for test in tests:
        try:
            test()
            passed += 1
            print(f"[PASS] {test.__name__}")

        except AssertionError:
            print(f"[FAIL] {test.__name__}")

        except Exception as error:
            print(f"[ERROR] {test.__name__}: {error}")

    print(f"\nTests passed: {passed}/{len(tests)}")