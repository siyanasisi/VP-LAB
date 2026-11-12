class ItemNotAvailableException(Exception):
    pass


class MenuItem:
    def __init__(self, name, price, is_available=True):
        self.name = name
        self.price = price
        self.is_available = is_available


class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.items = []

    def add_item(self, menu_item):
        if not menu_item.is_available:
            raise ItemNotAvailableException("Item is not available!")

        self.items.append(menu_item)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.price
        return total


item1 = MenuItem("Pizza", 15)
item2 = MenuItem("Burger", 12)
item3 = MenuItem("Pasta", 18, False)

order = Order(1)

try:
    order.add_item(item1)
    order.add_item(item2)
    order.add_item(item3)

except ItemNotAvailableException as e:
    print("Error:", e)

print("Order ID:", order.order_id)
print("total:", order.calculate_total())
