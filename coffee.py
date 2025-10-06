class Coffee:
    _all = []

    def __init__(self, name):
        self._name = None
        self.name = name
        Coffee._all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if self._name is not None:
            raise Exception("Coffee name cannot be changed.")
        if isinstance(value, str) and len(value) >= 3:
            self._name = value
        else:
            raise Exception("Coffee name must be at least 3 characters.")

    def orders(self):
        return [order for order in Order.all_orders if order.coffee == self]

    def customers(self):
        return list({order.customer for order in self.orders()})

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        prices = [order.price for order in self.orders()]
        return sum(prices) / len(prices) if prices else 0

    @classmethod
    def most_aficionado(cls, coffee):
        customer_spending = {}
        for order in coffee.orders():
            customer_spending[order.customer] = customer_spending.get(order.customer, 0) + order.price
        return max(customer_spending, key=customer_spending.get, default=None)
from order import Order