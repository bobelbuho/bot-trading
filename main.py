from broker_oanda import get_candles, place_order, get_balance
from strategy import apply_strategy
from risk import calculate_units
import time

PAIR = "EUR_USD"
RISK_PERCENT = 0.01

print("🤖 BOT FOREX AVEC STRATÉGIE AVANCÉE DÉMARRÉ")

while True:
    try:
        candles = get_candles(PAIR)
        signal, atr, strategy_type = apply_strategy(candles)

        if signal:
            balance = get_balance()
            price = float(candles[-1]["mid"]["c"])
            units = calculate_units(balance, RISK_PERCENT, atr)

            if units <= 0:
                print("⚠️ Units invalides")
                continue

            # 🎯 Gestion SL / TP différente selon stratégie
            if strategy_type == "FAKE_BREAKOUT":
                sl_multiplier = 0.5
                tp_multiplier = 1
            else:
                sl_multiplier = 1
                tp_multiplier = 1.8

            if signal == "BUY":
                sl = price - sl_multiplier * atr
                tp = price + tp_multiplier * atr
            else:
                sl = price + sl_multiplier * atr
                tp = price - tp_multiplier * atr

            response = place_order(
                PAIR,
                units,
                signal,
                sl,
                tp
            )

            print(f"✅ {strategy_type} | {signal} | Units: {units}")
            print(f"SL: {sl} | TP: {tp}")

        else:
            print("⏳ Aucun signal")

        time.sleep(900)

    except Exception as e:
        print("❌ ERREUR:", e)
        time.sleep(60)