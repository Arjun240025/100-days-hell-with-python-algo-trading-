#price_data =[10,20,304,40,50]
#if price_data[-1] > price_data[-2]:
 #   print("Buy")
#elif price_data[-1] < price_data[-2]:
 #   print("Sell")
#else:
 #   print("Hold")


import yfinance as yf


class MyStrategy:

    def __init__(self, symbol):
        self.symbol = symbol

    def get_pricedata(self):

        data = yf.download(
            self.symbol,
            period="1mo",
            interval="1d",
            progress=False
        )

        close = data["Close"]

        if hasattr(close, "columns"):
            close = close.iloc[:, 0]

        return close.dropna()

    def generate_signal(self, price_data):

        if len(price_data) < 2:
            return "Hold"

        current = float(price_data.iloc[-1])
        previous = float(price_data.iloc[-2])

        if current > previous:
            return "Buy"

        elif current < previous:
            return "Sell"

        else:
            return "Hold"


# Create object
strategy = MyStrategy("AAPL")

# Get price data
price_data = strategy.get_pricedata()

# Generate signal
signal = strategy.generate_signal(price_data)

# Display result
print("Current:", price_data.iloc[-1])
print("Previous:", price_data.iloc[-2])
print("Signal:", signal)