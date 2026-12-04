
class Customer:
    def __init__(self, name, phone, id=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Customer name cannot be empty")

        if not isinstance(phone, str) or not phone.strip():
            raise ValueError("Phone cannot be empty")

        self.id = id
        self.name = name.strip()
        self.phone = phone.strip()

    def update_phone(self, new_phone):
        if not isinstance(new_phone, str) or not new_phone.strip():
            raise ValueError("Phone cannot be empty")

        self.phone = new_phone.strip()

    def change_name(self, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def __str__(self):
        return f"ID: {self.id} | Name: {self.name} | Phone: {self.phone}"
