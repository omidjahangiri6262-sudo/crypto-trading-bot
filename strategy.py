

import pandas as pd
import numpy as np


def analyze_market(df):
    if df is None or len(df) < 60:
        return {"signal": "WAIT"}

    df = df.copy()

    # میانگین‌های متحرک
    df["ema20"] = df["close"].ewm(span=20, adjust=False).mean()
    df["ema50"] = df["close"].ewm(span=50, adjust=False).mean()

    # شاخص قدرت نسبی RSI
    delta = df["close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    df["rsi"] = 100 - (100 / (1 + rs))

    # بررسی حجم معاملات
    df["volume_avg"] = df["volume"].rolling(20).mean()

    # حمایت و مقاومت تقریبی
    support = df["low"].iloc[-21:-1].min()
    resistance = df["high"].iloc[-21:-1].max()

    last = df.iloc[-1]

    signal = "WAIT"
    reasons = []
    score = 0

    # شرایط لانگ
    if (
        last["ema20"] > last["ema50"]
        and last["close"] > last["ema20"]
        and 50 < last["rsi"] < 70
    ):
        signal = "LONG"
        score += 2
        reasons.append("روند صعودی و RSI مناسب")

        if last["volume"] > last["volume_avg"]:
            score += 1
            reasons.append("حجم معاملات بالاتر از میانگین")

        if last["close"] > resistance:
            score += 1
            reasons.append("شکست مقاومت")

    # شرایط شورت
    elif (
        last["ema20"] < last["ema50"]
        and last["close"] < last["ema20"]
        and 30 < last["rsi"] < 50
    ):
        signal = "SHORT"
        score += 2
        reasons.append("روند نزولی و RSI مناسب")

        if last["volume"] > last["volume_avg"]:
            score += 1
            reasons.append("حجم معاملات بالاتر از میانگین")

        if last["close"] < support:
            score += 1
            reasons.append("شکست حمایت")

    confidence = min(score * 25, 100)

    return {
        "signal": signal,
        "price": float(last["close"]),
        "rsi": round(float(last["rsi"]), 2),
        "ema20": float(last["ema20"]),
        "ema50": float(last["ema50"]),
        "support": float(support),
        "resistance": float(resistance),
        "volume": float(last["volume"]),
        "volume_avg": float(last["volume_avg"]),
        "confidence": confidence,
        "reasons": reasons
    }
