class Coffee:
    """A coffee with a size and a price that can receive a tip."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self._size = None
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Thank the customer and add one unit to the coffee price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1