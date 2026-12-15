
    
import time
import pandas as pd

from market_data import BinanceMarketData
from strategy import analyze_market
from signal_manager import SignalManager

TIMEFRAME = "15m"
SCAN_INTERVAL = 60


def main():
    market = BinanceMarketData()
    signal_manager = SignalManager()

    print("CRYPTO SIGNAL BOT STARTED")
    print("MODE: SIGNAL ONLY - NO REAL ORDERS")

    while True:
        try:
            markets = market.get_markets()
            print(f"\nScanning {len(markets)} markets...")

            for symbol in markets:
                try:
                    candles = market.get_candles(
                        symbol,
                        TIMEFRAME,
                        100
                    )

                    if not candles:
                        continue

                    df = pd.DataFrame(candles)
                    analysis = analyze_market(df)
                    analysis["symbol"] = symbol

                    signal = signal_manager.create_signal(
                        analysis
                    )

                    if signal:
                        print("\n========== NEW SIGNAL ==========")
                        for key, value in signal.items():
                            print(f"{key}: {value}")
                        print("================================")

                    time.sleep(0.15)

                except Exception as error:
                    print(f"Error on {symbol}: {error}")

            print("\nScan completed.")
            time.sleep(SCAN_INTERVAL)

        except Exception as error:
            print("Market connection error:", error)
            time.sleep(30)


if __name__ == "__main__":
    main()

