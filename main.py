# KCEX Crypto Trading Bot

import time

COINS = [
    "BTC_USDT",
    "ETH_USDT",
    "SOL_USDT",
    "BNB_USDT",
    "XRP_USDT",
    "ADA_USDT",
    "DOGE_USDT",
    "ZEC_USDT",
    "NIGHT_USDT",
    "LINK_USDT"
]

CAPITAL = 100
RISK_PERCENT = 1
TRADING_MODE = "DEMO"

def analyze_market(symbol):
    print(f"Analyzing {symbol}...")

def main():
    print("Crypto Trading Bot Started")
    print("Mode:", TRADING_MODE)

    while True:
        for coin in COINS:
            analyze_market(coin)

        time.sleep(60)

if __name__ == "__main__":
    main()
