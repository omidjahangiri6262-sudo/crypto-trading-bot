
import requests


class BinanceMarketData:

    BASE_URL = "https://fapi.binance.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "CryptoTradingBot/1.0"
        })

    def _request(self, endpoint, params=None):
        url = self.BASE_URL + endpoint

        response = self.session.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        return response.json()

    def get_markets(self):
        data = self._request("/fapi/v1/exchangeInfo")

        markets = []

        for item in data["symbols"]:
            if (
                item.get("status") == "TRADING"
                and item.get("quoteAsset") == "USDT"
                and item.get("contractType") == "PERPETUAL"
            ):
                markets.append(item["symbol"])

        return markets

    def get_ticker(self, symbol):
        data = self._request(
            "/fapi/v1/ticker/price",
            {"symbol": symbol}
        )

        return {
            "symbol": data["symbol"],
            "price": float(data["price"])
        }

    def get_candles(
        self,
        symbol,
        timeframe="15m",
        limit=100
    ):
        data = self._request(
            "/fapi/v1/klines",
            {
                "symbol": symbol,
                "interval": timeframe,
                "limit": min(max(int(limit), 1), 1000)
            }
        )

        candles = []

        for item in data:
            candles.append({
                "time": item[0],
                "open": float(item[1]),
                "high": float(item[2]),
                "low": float(item[3]),
                "close": float(item[4]),
                "volume": float(item[5])
            })

        return candles
