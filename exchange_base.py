
from abc import ABC, abstractmethod


class ExchangeBase(ABC):

    @abstractmethod
    def get_markets(self):
        pass

    @abstractmethod
    def get_ticker(self, symbol):
        pass

    @abstractmethod
    def get_candles(self, symbol, timeframe, limit=100):
        pass

    @abstractmethod
    def place_order(self, symbol, side, order_type, quantity):
        pass

    @abstractmethod
    def get_balance(self):
        pass
