class Category:
    def __init__(self, name, id=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Category name cannot be empty")

        self.id = id
        self.name = name.strip()

    def change_name(self, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Category name cannot be empty")

        self.name = new_name.strip()

    def __str__(self):
        return f"ID: {self.id} | Category: {self.name}"