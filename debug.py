from customer import Customer
from coffee import Coffee
from order import Order

c1 = Customer("Collins")
c2 = Customer("Milo")
c3 = Customer("Mary")

latte = Coffee("Latte")
mocha = Coffee("Mocha")

c1.create_order(latte, 5.0)
c1.create_order(latte, 6.0)
c2.create_order(latte, 10.0)
c2.create_order(mocha, 4.0)

print("Latte orders:", latte.num_orders())
print("Latte avg price:", latte.average_price())
print("Latte customers:", [c.name for c in latte.customers()])
print("Most aficionado (Latte):", Customer.most_aficionado(latte).name)
