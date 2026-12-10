"""Evaluate a conventional momentum factor on generated futures-like prices."""

import json

import numpy as np
import pandas as pd


def synthetic_prices(sessions=160, instruments=30, seed=17):
    """The symbols and prices here are generated, with no external inputs."""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2020-01-02", periods=sessions)
    symbols = [f"SYN-FUT-{i:02}" for i in range(instruments)]
    index = pd.MultiIndex.from_product([dates, symbols], names=["date", "symbol"])
    log_changes = rng.normal(0, 0.013, (sessions, instruments))
    close = 100 * np.exp(np.cumsum(log_changes, axis=0))
    open_ = close * np.exp(rng.normal(0, 0.003, close.shape))
    return pd.DataFrame(
        {"open": open_.ravel(), "close": close.ravel()}, index=index
    ).reset_index()


def evaluate(prices, lookback=20, n_groups=5):
    by_symbol = prices.groupby("symbol", sort=False)
    signal = prices.assign(
        factor=by_symbol["close"].pct_change(lookback, fill_method=None),
        future_label=np.log(by_symbol["open"].shift(-2) / by_symbol["open"].shift(-1)),
    )
    ranked = signal.dropna(subset=["factor"]).sort_values(["date", "factor", "symbol"])
    by_date = ranked.groupby("date", sort=False)
    ranked = ranked.assign(
        layer=1 + by_date.cumcount() * n_groups // by_date["symbol"].transform("size")
    )

    pairs = ranked.dropna(subset=["future_label"])
    daily_ic = pairs.groupby("date")[["factor", "future_label"]].apply(
        lambda day: day["factor"].rank().corr(day["future_label"].rank())
    )
    layers = ranked.groupby(["date", "layer"])["future_label"].agg(["mean", "size", "count"])
    layer_means = layers["mean"].where(layers["size"] == layers["count"]).unstack()
    spread = (layer_means[n_groups] - layer_means[1]).dropna()

    return {
        "synthetic": True,
        "assets": int(prices["symbol"].nunique()),
        "valid_rank_ic_sessions": int(daily_ic.count()),
        "valid_spread_sessions": int(spread.count()),
        "mean_rank_ic": round(float(daily_ic.mean()), 6),
        "mean_high_minus_low_bps": round(float(spread.mean() * 10_000), 4),
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(synthetic_prices()), indent=2, allow_nan=False))
