class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Sellling Price: {}".format(self.__maxprice))

    def setMaxPrice(self, price):
        self.maxprice = price

c = Computer()
c.sell()

# change the price
c.__maxprice = 1000
c.sell()

# using setterfunction
c.setMaxPrice(1000)
c.sell()

