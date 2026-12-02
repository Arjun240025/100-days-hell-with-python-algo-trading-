from datetime import datetime
import time

try:
    import yfinance as yf
except ImportError:
    yf = None


class MyTradingStrategy:
    def __init__(self, name):
        self.__name = name

    def generate_signal(self, price_data):
        print("This method is intended to be overridden")
        return "Hold"

    @property
    def name(self):
        return self.__name


class MySmaTradingStrategy(MyTradingStrategy):
    def __init__(self, swindow, lwindow):
        if swindow <= 0 or lwindow <= 0:
            raise ValueError("Window sizes must be positive")
        if swindow > lwindow:
            raise ValueError("Short window must be <= long window")

        self.__swindow = swindow
        self.__lwindow = lwindow
        super().__init__("My SMA Trading Strategy")

    def generate_signal(self, price_data):
        if len(price_data) < self.__lwindow:
            return "Hold"

        short_avg = sum(price_data[-self.__swindow:]) / self.__swindow
        long_avg = sum(price_data[-self.__lwindow:]) / self.__lwindow

        if short_avg > long_avg:
            return "Buy"
        elif short_avg < long_avg:
            return "Sell"
        else:
            return "Hold"

    @property
    def swindow(self):
        return self.__swindow

    @property
    def lwindow(self):
        return self.__lwindow


class MyTrade:
    def __init__(self, strategy_name, signal, amount):
        self.__strategy_name = strategy_name
        self.__signal = signal
        self.__amount = amount
        self.__timestamp = datetime.now()

    def execute(self):
        print(
            f"Executed {self.__signal} trade | "
            f"Strategy: {self.__strategy_name} | "
            f"Amount: ${self.__amount:.2f} | "
            f"Time: {self.__timestamp:%Y-%m-%d %H:%M:%S}"
        )

    @property
    def strategy_name(self):
        return self.__strategy_name

    @property
    def signal(self):
        return self.__signal

    @property
    def amount(self):
        return self.__amount

    @property
    def timestamp(self):
        return self.__timestamp


class MockTradingAPI:
    def __init__(self, balance):
        self.__balance = float(balance)

    def place_order(self, trade, price):
        cost = trade.amount * price

        if trade.signal == "Buy" and self.__balance >= cost:
            self.__balance -= cost
            print(f"Placed BUY at ${price:.2f} | Remaining balance: ${self.__balance:.2f}")
        elif trade.signal == "Sell":
            self.__balance += cost
            print(f"Placed SELL at ${price:.2f} | Remaining balance: ${self.__balance:.2f}")
        else:
            print("Insufficient balance or invalid signal")

    @property
    def balance(self):
        return self.__balance


class MyTradingSystem:
    def __init__(self, api, strategy, symbol):
        self.__api = api
        self.__strategy = strategy
        self.__symbol = symbol
        self.__price_data = []

    def fetch_price_data(self):
        if yf is None:
            print("Install yfinance first: pip install yfinance")
            return None

        try:
            data = yf.download(
                tickers=self.__symbol,
                period="1d",
                interval="1m",
                progress=False,
                auto_adjust=False
            )

            if data.empty:
                print("No data fetched")
                return None

            close = data["Close"]

            # Works with both normal and MultiIndex yfinance output.
            if hasattr(close, "columns"):
                close = close.iloc[:, 0]

            price = float(close.dropna().iloc[-1])
            self.__price_data.append(price)

            if len(self.__price_data) > self.__strategy.lwindow:
                self.__price_data.pop(0)

            print(f"Fetched {self.__symbol} price: ${price:.2f}")
            return price

        except Exception as e:
            print(f"Could not fetch market data: {e}")
            return None

    def run(self):
        price = self.fetch_price_data()

        if price is None:
            return

        signal = self.__strategy.generate_signal(self.__price_data)
        print(f"Generated Signal: {signal}")

        if signal in ["Buy", "Sell"]:
            trade = MyTrade(self.__strategy.name, signal, 1)
            trade.execute()
            self.__api.place_order(trade, price)

    @property
    def api(self):
        return self.__api

    @property
    def strategy(self):
        return self.__strategy

    @property
    def symbol(self):
        return self.__symbol


# ---------------- MAIN PROGRAM ----------------

symbol = "AAPL"

api = MockTradingAPI(balance=10000)
strategy = MySmaTradingStrategy(3, 5)
system = MyTradingSystem(api, strategy, symbol)

for _ in range(3):
    system.run()
    print(f"Remaining balance: ${api.balance:.2f}")
    time.sleep(2)
