from customer import Customer
from pathlib import Path
import sqlite3
path = Path(__file__).parent / "store.db"

def get_connection():
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def add(name, phone):
    item = Customer(name, phone)
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

    
        cursor.execute("""
        INSERT INTO customers(name, phone)
        VALUES(?, ?)
        """, (item.name, item.phone))

        con.commit()
        print("success")

    except sqlite3.IntegrityError as e:
        if con:
            con.rollback()
        print("Data error:", e)

    except sqlite3.Error as e:
        if con:
            con.rollback()
        print("Database error:", e)

    finally:
        if con:
            con.close()


def show():
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("SELECT * FROM customers")
        customers = cursor.fetchall()

        for row in customers:
            item = Customer(
                name=row[1],
                phone=row[2],
                id=row[0]
        )
        print(item)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()


def searchid(id):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        SELECT * FROM customers
        WHERE id = ?
        """, (id,))

        customer = cursor.fetchone()

        if customer is not None:
            print(customer)
        else:
            print("not found")

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()


def delete(id):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        DELETE FROM customers
        WHERE id = ?
        """, (id,))

        con.commit()

        if cursor.rowcount > 0:
            print("success")
        else:
            print("not found")

    except sqlite3.IntegrityError as e:
        if con:
            con.rollback()
        print("Data error:", e)

    except sqlite3.Error as e:
        if con:
            con.rollback()
        print("Database error:", e)

    finally:
        if con:
            con.close()


def update(phone, name):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        UPDATE customers
        SET phone = ?
        WHERE id = ?
        """, (phone, id))

        con.commit()

        if cursor.rowcount > 0:
            print("success")
        else:
            print("not found")

    except sqlite3.IntegrityError as e:
        if con:
            con.rollback()
        print("Data error:", e)

    except sqlite3.Error as e:
        if con:
            con.rollback()
        print("Database error:", e)

    finally:
        if con:
            con.close()
