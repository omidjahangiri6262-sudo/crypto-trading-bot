
import pandas as pd
import numpy as np

def analyze_market(df):
    if len(df) < 50:
        return {"signal": "WAIT"}

    df = df.copy()

    df["ema20"] = df["close"].ewm(span=20).mean()
    df["ema50"] = df["close"].ewm(span=50).mean()

    delta = df["close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    df["rsi"] = 100 - (100 / (1 + rs))

    last = df.iloc[-1]
    previous = df.iloc[-2]

    signal = "WAIT"

    if (
        last["ema20"] > last["ema50"]
        and last["rsi"] > 50
        and last["rsi"] < 70
        and last["close"] > last["ema20"]
    ):
        signal = "LONG"

    elif (
        last["ema20"] < last["ema50"]
        and last["rsi"] < 50
        and last["rsi"] > 30
        and last["close"] < last["ema20"]
    ):
        signal = "SHORT"

    return {
        "signal": signal,
        "price": float(last["close"]),
        "rsi": float(last["rsi"]),
        "ema20": float(last["ema20"]),
        "ema50": float(last["ema50"])
    }
