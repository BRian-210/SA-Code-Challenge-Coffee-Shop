#!/usr/bin/env python3
import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_customer_init_and_name_validation():
    # Valid name
    customer = Customer("Alice")
    assert customer.name == "Alice"
    
    # Invalid names
    with pytest.raises(Exception):
        Customer("")  # Too short
    with pytest.raises(Exception):
        Customer("A" * 16)  # Too long
    with pytest.raises(Exception):
        Customer(123)  # Not a string

def test_customer_orders():
    customer = Customer("Alice")
    coffee = Coffee("Espresso")
    order1 = customer.create_order(coffee, 3.5)
    order2 = customer.create_order(coffee, 4.0)
    assert len(customer.orders()) == 2
    assert all(order in customer.orders() for order in [order1, order2])

def test_customer_coffees():
    customer = Customer("Alice")
    coffee1 = Coffee("Espresso")
    coffee2 = Coffee("Latte")
    customer.create_order(coffee1, 3.5)
    customer.create_order(coffee2, 4.0)
    assert set(customer.coffees()) == {coffee1, coffee2}