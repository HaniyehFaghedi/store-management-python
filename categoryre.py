
from category import Category
from pathlib import Path
import sqlite3

path = Path(__file__).parent / "store.db"


def get_connection():
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def add(name):
    con = None
    try:
        item = Category(name)

        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        INSERT INTO categories(name)
        VALUES(?)
        """, (item.name,))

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

        cursor.execute("SELECT * FROM categories")
        categories = cursor.fetchall()

        for row in categories:
            item = Category(name=row[1], id=row[0])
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
        SELECT * FROM categories
        WHERE id = ?
        """, (id,))

        category = cursor.fetchone()

        if category is not None:
            print(category)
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
        DELETE FROM categories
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


def update(name, id):
    con = None
    try:
        if not isinstance(name, str) or not name.strip():
            print("Category name cannot be empty")
            return

        name = name.strip()
        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
        UPDATE categories
        SET name = ?
        WHERE id = ?
        """, (name, id))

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
