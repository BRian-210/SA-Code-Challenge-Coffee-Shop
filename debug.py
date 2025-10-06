#!/usr/bin/env python3
from customer import Customer
from coffee import Coffee
from order import Order
import ipdb

def setup_debug_environment():
    # Create some test instances
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")

    coffee1 = Coffee("Espresso")
    coffee2 = Coffee("Latte")

    # Create some orders
    order1 = customer1.create_order(coffee1, 3.5)
    order2 = customer1.create_order(coffee2, 4.0)
    order3 = customer2.create_order(coffee1, 3.0)
    
    # Print initial setup for reference
    print("Debug Environment Setup:")
    print(f"Customers: {customer1.name}, {customer2.name}")
    print(f"Coffees: {coffee1.name}, {coffee2.name}")
    print(f"Orders: {len(Order.all_orders)} created")
    
    # Start the debugger
    ipdb.set_trace()

if __name__ == "__main__":
    setup_debug_environment()