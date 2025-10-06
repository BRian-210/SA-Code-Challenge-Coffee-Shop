class Order:
    all_orders = []

    def __init__(self, customer, coffee, price):
        self.customer = customer  # Use property setter for validation
        self.coffee = coffee     # Use property setter for validation
        self._price_set = False  
        self.price = price       # triggers validation
               
        self._price_set = True
        Order.all_orders.append(self)

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        if not isinstance(value, Customer):
            raise Exception("Customer must be a Customer instance")
        self._customer = value

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        if not isinstance(value, Coffee):
            raise Exception("Coffee must be a Coffee instance")
        self._coffee = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if getattr(self, '_price_set', False):
            raise Exception("Price cannot be changed after creation")
        if not isinstance(value, (int, float)) or not (1.0 <= value <= 10.0):
            raise Exception("Price must be a number between 1.0 and 10.0")
        self._price = float(value)
from customer import Customer
from coffee import Coffee
