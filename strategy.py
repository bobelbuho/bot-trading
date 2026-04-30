import pandas as pd
import ta


def detect_fake_breakout(df):
    last = df.iloc[-1]
    prev = df.iloc[-2]

    # Support cassé puis rejet (BUY)
    if prev["low"] < df["low"].rolling(20).min().iloc[-2]:
        if last["close"] > prev["low"]:
            return "BUY"

    # Résistance cassée puis rejet (SELL)
    if prev["high"] > df["high"].rolling(20).max().iloc[-2]:
        if last["close"] < prev["high"]:
            return "SELL"

    return None


def apply_strategy(candles):
    data = []
    for c in candles:
        data.append({
            "open": float(c["mid"]["o"]),
            "high": float(c["mid"]["h"]),
            "low": float(c["mid"]["l"]),
            "close": float(c["mid"]["c"])
        })

    df = pd.DataFrame(data)

    # Indicateurs
    df["ema20"] = ta.trend.EMAIndicator(df["close"], 20).ema_indicator()
    df["ema200"] = ta.trend.EMAIndicator(df["close"], 200).ema_indicator()
    df["rsi"] = ta.momentum.RSIIndicator(df["close"]).rsi()
    df["atr"] = ta.volatility.AverageTrueRange(
        df["high"], df["low"], df["close"]
    ).average_true_range()

    last = df.iloc[-1]

    # 🔥 PRIORITÉ 1 : FAKE BREAKOUT
    fake_signal = detect_fake_breakout(df)
    if fake_signal:
        return fake_signal, last["atr"], "FAKE_BREAKOUT"

    # 🔁 PRIORITÉ 2 : TREND PULLBACK
    if last["close"] > last["ema200"] and last["ema20"] > last["ema200"]:
        if 40 <= last["rsi"] <= 55:
            return "BUY", last["atr"], "TREND"

    if last["close"] < last["ema200"] and last["ema20"] < last["ema200"]:
        if 45 <= last["rsi"] <= 60:
            return "SELL", last["atr"], "TREND"

    return None, None, None