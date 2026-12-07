import sqlite3
from pathlib import Path
path=Path(__file__).parent/("store.db")
def create_tables():
    con=sqlite3.connect(path)
    cursor=con.cursor()
    try:
        cursor.execute("PRAGMA FOREIGN_keys=ON")
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories(
            id INTEGER PRIMARY KEY AUTOINCREMENT ,
            name TEXT NOT NULL UNIQUE)
            """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT ,
        name TEXT NOT NULL UNIQUE,
        price INTEGER CHECK (price>=0) NOT NULL,
        count INTEGER CHECK (count>=0) NOT NULL,
        categoryid INTEGER,
        FOREIGN KEY (categoryid) REFERENCES categories(id))
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers(
            id INTEGER PRIMARY KEY AUTOINCREMENT ,
            name TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE)
            """)
        con.commit()
        print("Database created successfully!")
    except sqlite3.Error:
        con.rollback()
        raise
    finally:
        con.close()
        