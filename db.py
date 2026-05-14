import json
import mysql.connector

# =====================================================
# DB CONNECTION
# =====================================================

def create_database():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz"
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS woolmart")
    conn.close()

def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="woolmart"
    )

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            product_url TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_product(
    url_list
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT IGNORE INTO  products(product_url)
    VALUES (%s)
    """

    data = [(url,) for url in url_list]

    cursor.executemany(query, data)
    conn.commit()
    conn.close()
    cursor.close()