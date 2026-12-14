
from exchange_base import ExchangeBase


class PaperExchange(ExchangeBase):

    def __init__(self, initial_balance=100):
        self.balance = float(initial_balance)
        self.prices = {}
        self.orders = []

    def update_price(self, symbol, price):
        self.prices[symbol] = float(price)

    def get_markets(self):
        return list(self.prices.keys())

    def get_ticker(self, symbol):
        if symbol not in self.prices:
            return None

        return {
            "symbol": symbol,
            "price": self.prices[symbol]
        }

    def get_candles(self, symbol, timeframe, limit=100):
        return []

    def place_order(self, symbol, side, order_type, quantity):
        if symbol not in self.prices:
            return {"status": "error", "message": "Price unavailable"}

        if side.upper() not in ("LONG", "SHORT"):
            return {"status": "error", "message": "Invalid side"}

        if quantity <= 0:
            return {"status": "error", "message": "Invalid quantity"}

        order = {
            "symbol": symbol,
            "side": side.upper(),
            "type": order_type,
            "quantity": float(quantity),
            "price": self.prices[symbol],
            "status": "SIMULATED"
        }

        self.orders.append(order)
        return order

    def get_balance(self):
        return {
            "currency": "USDT",
            "available": self.balance
        }

    def get_orders(self):
        return self.orders
