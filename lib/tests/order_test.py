#!/usr/bin/env python3
import pytest
from customer import Customer
from coffee import Coffee
from order import Order

@pytest.fixture
def alice():
    return Customer("Alice")

@pytest.fixture
def espresso():
    return Coffee("Espresso")

def test_order_init_and_price_validation(alice, espresso):
    order = Order(alice, espresso, 3.5)
    assert order.price == 3.5
    assert order.customer == alice

    with pytest.raises(Exception):
        Order(alice, espresso, 0.5)  # Price cannot be changed after creation

    with pytest.raises(Exception):
        Order(alice, espresso, 15.0) # Price too high

    with pytest.raises(Exception):
        Order(alice, espresso, "free") # Price not a number

def test_order_relationships(alice, espresso):
    Order.all_orders.clear()
    order = alice.create_order(espresso, 3.5)
    assert order.customer == alice
    assert order.coffee == espresso
    assert len(Order.all_orders) == 1