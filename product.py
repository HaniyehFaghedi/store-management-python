from product import product
class Product:
    def __init__(self, name, price, count, categoryid, id=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty")

        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number")

        if not isinstance(count, int) or count < 0:
            raise ValueError("Count must be a non-negative integer")

        if categoryid is not None and not isinstance(categoryid, int):
            raise TypeError("Category ID must be an integer")

        self.id = id
        self.name = name.strip()
        self.price = price
        self.count = count
        self.categoryid = categoryid

    def inventory_value(self):
        return self.price * self.count

    def __str__(self):
        return (
            f"ID: {self.id} | Name: {self.name} | "
            f"Price: {self.price} | Count: {self.count} | "
            f"Category ID: {self.categoryid}"
        )
