class CartIterator:
    def __init__(self, cart):
        if not cart:
            raise ValueError("❌ Cart is empty")
        self.cart = cart
        self.index = 0

    def __iter__(self): return self
    def __next__(self):
        if self.index >= len(self.cart):
            raise StopIteration
        item = self.cart[self.index]
        self.index += 1
        return item

cart = ["Laptop - Jesy", "Mobile - Liya", "Shoes - Vino", "Book - John Kennedy"]
print("\nCart Items:")
for item in CartIterator(cart):
    print(item)
