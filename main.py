

import time
import pandas as pd

import config
from market_data import BinanceMarketData
from strategy import analyze_market
from signal_manager import SignalManager
from risk_manager import RiskManager


def main():
    market = BinanceMarketData()
    signal_manager = SignalManager()

    risk_manager = RiskManager(
        risk_percent=config.RISK_PERCENT,
        max_open_positions=config.MAX_OPEN_POSITIONS
    )

    print("CRYPTO SIGNAL BOT STARTED")
    print("MODE: SIGNAL ONLY - NO REAL ORDERS")
    print("DATA SOURCE: Binance Futures")
    print(f"CAPITAL: {config.INITIAL_CAPITAL} USDT")
    print(f"RISK: {config.RISK_PERCENT}%")
    print(f"TIMEFRAME: {config.TIMEFRAME}")

    while True:
        try:
            markets = market.get_markets()
            print(f"\nScanning {len(markets)} markets...")

            for symbol in markets:
                try:
                    candles = market.get_candles(
                        symbol,
                        config.TIMEFRAME,
                        100
                    )

                    if not candles:
                        continue

                    df = pd.DataFrame(candles)
                    analysis = analyze_market(df)
                    analysis["symbol"] = symbol

                    side = analysis.get("signal")

                    if side == "LONG" and not config.ENABLE_LONG:
                        continue

                    if side == "SHORT" and not config.ENABLE_SHORT:
                        continue

                    signal = signal_manager.create_signal(analysis)

                    if signal:
                        position = risk_manager.calculate_position(
                            balance=config.INITIAL_CAPITAL,
                            entry_price=signal["entry"],
                            stop_loss=signal["stop_loss"],
                            side=signal["direction"]
                        )

                        if position.get("status") != "success":
                            print("Risk calculation error:", position)
                            continue

                        print("\n========== NEW SIGNAL ==========")

                        for key, value in signal.items():
                            print(f"{key}: {value}")

                        print("\n--- RISK MANAGEMENT ---")

                        for key, value in position.items():
                            print(f"{key}: {value}")

                        print("================================")

                    time.sleep(0.15)

                except Exception as error:
                    print(f"Error on {symbol}: {error}")

            print("\nScan completed.")
            time.sleep(config.SCAN_INTERVAL)

        except Exception as error:
            print("Market connection error:", error)
            time.sleep(30)


if __name__ == "__main__":
    main()
