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


objStrategy = MySmaTradingStrategy(3, 5)

print(objStrategy.generate_signal([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(objStrategy.swindow)
print(objStrategy.lwindow)
print(objStrategy.name)