from db import *
import hashlib
import time

# create hash table
def create_table2():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS hash_products (
        id BIGINT AUTO_INCREMENT PRIMARY KEY,
        url_hash CHAR(32) NOT NULL,

        product_url TEXT NOT NULL,
        INDEX idx_url_hash(url_hash)

    )
    """

    cursor.execute(query)

    conn.commit()

    cursor.close()
    conn.close()


# fetch original urls
# def fetch_product_url():

#     conn = get_connection()
#     cursor = conn.cursor()

#     query = """
#         SELECT id, product_url
#         FROM products
#         WHERE id BETWEEN %s AND %s
#     """

#     cursor.execute(query, (300001, 600000))

#     rows = cursor.fetchall()

#     print("Total Rows:", len(rows))

#     cursor.close()
#     conn.close()

#     return rows



def create_100k_url_table():
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("""
        INSERT INTO hash_products (product_url, url_hash)
        SELECT product_url, MD5(product_url)
        FROM products
        LIMIT 1000000;
            """)

    conn.commit()
    print("Inserted 10 lakh URLs")

# fast search
def search_url(url):

    conn = get_connection()
    cursor = conn.cursor()

    url_hash = hashlib.md5(url.encode()).hexdigest()

    query = """
        SELECT 1
        FROM hash_products
        WHERE url_hash = %s
        LIMIT 1
    """

    start = time.time()

    cursor.execute(query, (url_hash,))

    exists = cursor.fetchone() is not None

    end = time.time()

    print("Exists:", exists)
    print("Search Time:", end - start)

    cursor.close()
    conn.close()


create_table2()
# print

create_100k_url_table()

# url=input("Enter Your Url::")
# search_url(url)