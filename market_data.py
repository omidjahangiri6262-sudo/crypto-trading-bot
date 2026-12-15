

import requests


class BinanceMarketData:
    BASE_URL = "https://fapi.binance.com"

    def __init__(self, max_markets=30):
        self.max_markets = max_markets
        self.session = requests.Session()

    def _request(self, endpoint, params=None):
        response = self.session.get(
            self.BASE_URL + endpoint,
            params=params,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    def get_markets(self):
        exchange_info = self._request("/fapi/v1/exchangeInfo")

        allowed = {
            item["symbol"]
            for item in exchange_info["symbols"]
            if item.get("status") == "TRADING"
            and item.get("quoteAsset") == "USDT"
            and item.get("contractType") == "PERPETUAL"
        }

        tickers = self._request("/fapi/v1/ticker/24hr")

        ranked = [
            item for item in tickers
            if item.get("symbol") in allowed
        ]

        ranked.sort(
            key=lambda item: float(item.get("quoteVolume", 0)),
            reverse=True
        )

        return [
            item["symbol"]
            for item in ranked[:self.max_markets]
        ]

    def get_candles(self, symbol, timeframe="15m", limit=100):
        data = self._request(
            "/fapi/v1/klines",
            {
                "symbol": symbol,
                "interval": timeframe,
                "limit": min(max(int(limit), 1), 1000)
            }
        )

        return [
            {
                "time": item[0],
                "open": float(item[1]),
                "high": float(item[2]),
                "low": float(item[3]),
                "close": float(item[4]),
                "volume": float(item[5])
            }
            for item in data
        ]
