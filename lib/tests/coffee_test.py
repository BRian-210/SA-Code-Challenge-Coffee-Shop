#!/usr/bin/env python3
import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_coffee_init_and_name_validation():
    # Valid name
    coffee = Coffee("Espresso")
    assert coffee.name == "Espresso"
    
    # Invalid names
    with pytest.raises(Exception):
        Coffee("Es")  # Too short
    with pytest.raises(Exception):
        Coffee(123)  # Not a string
    coffee = Coffee("Latte")
    with pytest.raises(Exception):
        coffee.name = "Capp"  # Immutable after creation

def test_coffee_orders_and_customers():
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")
    coffee = Coffee("Espresso")
    customer1.create_order(coffee, 3.5)
    customer2.create_order(coffee, 4.0)
    assert len(coffee.orders()) == 2
    assert set(coffee.customers()) == {customer1, customer2}

def test_coffee_aggregate_methods():
    customer = Customer("Alice")
    coffee = Coffee("Espresso")
    customer.create_order(coffee, 3.0)
    customer.create_order(coffee, 4.0)
    assert coffee.num_orders() == 2
    assert coffee.average_price() == 3.5

def test_coffee_most_aficionado():
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")
    coffee = Coffee("Espresso")
    customer1.create_order(coffee, 3.0)
    customer1.create_order(coffee, 4.0)
    customer2.create_order(coffee, 2.0)
    assert Coffee.most_aficionado(coffee) == customer1