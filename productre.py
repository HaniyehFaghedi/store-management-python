from product import Product
from pathlib import Path
import sqlite3
path = Path(__file__).parent / "store.db"

def get_connection():
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def add(name, price, count, categoryid):
    con = None
    try:
        item = Product(name, price, count, categoryid)

        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        INSERT INTO products(name, price, count, categoryid)
        VALUES(?,?,?,?)
        """, (item.name, item.price, item.count, item.categoryid))

        con.commit()
        print("success")

    except ValueError as e:
        print("Input error:", e)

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

        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        if not rows:
            print("No products found")
            return

        for row in rows:
            item = Product(
                name=row[1],
                price=row[2],
                count=row[3],
                categoryid=row[4],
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
        SELECT * FROM products
        WHERE id = ?
        """, (id,))

        rows = cursor.fetchall()
        
        if not rows:
            print("No products found")
            return
        
        for row in rows:
            item = Product(
                name=row[1],
                price=row[2],
                count=row[3],
                categoryid=row[4],
                id=row[0]
                )
            print(item)
    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()


def searchname(name):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        SELECT * FROM products
        WHERE name LIKE ?
        """, (f"%{name}%",))

        rows = cursor.fetchall()
        
        if not rows:
            print("No products found")
            return
        
        for row in rows:
            item = Product(
                name=row[1],
                price=row[2],
                count=row[3],
                categoryid=row[4],
                id=row[0]
                    )
            print(item)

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
        DELETE FROM products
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


def update(price, count, name):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        UPDATE products
        SET price = ?, count = ?
        WHERE name = ?
        """, (price, count, name))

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


def total():
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        SELECT SUM(price * count)
        FROM products
        """)

        value = cursor.fetchone()
        result = value[0] if value[0] is not None else 0
        print(result)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()

def sort():
    con=None
    try:
        con=get_connection()
        cursor=con.cursor()
        cursor.execute("""
        SELECT * FROM products
        ORDER BY price ASC
        """)
        rows = cursor.fetchall()
        
        if not rows:
            print("No products found")
            return
        
        for row in rows:
            item = Product(
                name=row[1],
                price=row[2],
                count=row[3],
                categoryid=row[4],
                id=row[0]
                    )
            print(item)
    except sqlite3.Error as e:
        print(e)
    finally:
        if con:
            con.close()


def showcategories():
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        SELECT products.name, products.price,
               products.count, categories.name
        FROM products
        INNER JOIN categories
        ON products.categoryid = categories.id
        """)

        products = cursor.fetchall()

        for item in products:
            print(item)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()
def low(threshold=5):
    con = None
    try:
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        SELECT * FROM products
        WHERE count <= ?
        ORDER BY count ASC
        """, (threshold,))

        products = cursor.fetchall()

        if not products:
            print("No low stock products")
            return

        for row in products:
            item = Product(
                name=row[1],
                price=row[2],
                count=row[3],
                categoryid=row[4],
                id=row[0]
            )
            print(item)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        if con:
            con.close()
