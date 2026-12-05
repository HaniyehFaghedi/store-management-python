import sqlite3
from pathlib import Path
def show_products_with_categories():
    
    path=Path(__file__).parent/("store.db")
    con=sqlite3.connect(path)
    cursor=con.cursor()
    cursor.execute("""
    SELECT products.name, products.price, categories.name
    FROM products
    INNER JOIN categories
    ON products.categoryid=categories.id
    """)
    result=cursor.fetchall()
    for row in result:
        print(row)
    con.close()