
import productre as product
import customerre as customer
import categoryre as category
import database


def get_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a valid number!")


def product_menu():
    while True:
        print("""
PRODUCT MANAGEMENT

1. Add Product
2. Show Products
3. Search Product
4. Update Product
5. Delete Product
6. Low Stock Products
7. Inventory Value
8. Back
""")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            price = get_int("Price: ")
            count = get_int("Count: ")
            categoryid = get_int("Category ID: ")
            product.add(name, price, count, categoryid)

        elif choice == "2":
            product.show()

        elif choice == "3":
            search = input("Search by ID or name? (1/2): ")
            if search == "1":
                id = get_int("Product ID: ")
                product.searchid(id)
            elif search == "2":
                name = input("Product name: ")
                product.searchname(name)
            else:
                print("Invalid choice!")

        elif choice == "4":
            name = input("Product name: ")
            price = get_int("New price: ")
            count = get_int("New count: ")
            product.update(price, count, name)

        elif choice == "5":
            id = get_int("Product ID: ")
            product.delete(id)

        elif choice == "6":
            product.low()

        elif choice == "7":
            product.total()

        elif choice == "8":
            break

        else:
            print("Invalid choice!")


def customer_menu():
    while True:
        print("""
CUSTOMER MANAGEMENT

1. Add Customer
2. Show Customers
3. Search Customer
4. Update Customer
5. Delete Customer
6. Back
""")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            customer.add(name, phone)

        elif choice == "2":
            customer.show()

        elif choice == "3":
            id = get_int("Customer ID: ")
            customer.searchid(id)

        elif choice == "4":
            name = input("Customer id: ")
            phone = input("New phone: ")
            customer.update(phone, id)

        elif choice == "5":
            id = get_int("Customer ID: ")
            customer.delete(id)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


def category_menu():
    while True:
        print("""
CATEGORY MANAGEMENT

1. Add Category
2. Show Categories
3. Search Category
4. Update Category
5. Delete Category
6. Back
""")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Category name: ")
            category.add(name)

        elif choice == "2":
            category.show()

        elif choice == "3":
            id = get_int("Category ID: ")
            category.searchid(id)

        elif choice == "4":
            name = input("New name: ")
            id = get_int("Category ID: ")
            category.update(name, id)

        elif choice == "5":
            id = get_int("Category ID: ")
            category.delete(id)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


def main():
    database.create_tables()

    while True:
        print("""
STORE MANAGEMENT SYSTEM

1. Product Management
2. Customer Management
3. Category Management
4. Search Products
5. Sort Products
6. Low Stock Products
7. Inventory Value
8. Products With Categories
9. Exit
""")

        choice = input("Choose: ")

        if choice == "1":
            product_menu()

        elif choice == "2":
            customer_menu()

        elif choice == "3":
            category_menu()

        elif choice == "4":
            name = input("Product name: ")
            product.searchname(name)

        elif choice == "5":
            product.sort()

        elif choice == "6":
            product.low()

        elif choice == "7":
            product.total()

        elif choice == "8":
            product.showcategories()

        elif choice == "9":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
