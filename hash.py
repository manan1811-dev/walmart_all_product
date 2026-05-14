from db import *
from rbloom import Bloom
import time

# Total expected URLs
TOTAL_ROWS = 110000000

# Create Bloom Filter
bf = Bloom(TOTAL_ROWS, 0.001)

def load_urls():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT product_url
        FROM products
        WHERE id BETWEEN %s AND %s
    """
    s=time.time()
    start_id = 1
    batch_size = 1000000

    for i in range(110):

        end_id = start_id + batch_size - 1

        print(f"\nBatch {i+1}")
        print(f"Loading IDs {start_id} -> {end_id}")

        cursor.execute(query, (start_id, end_id))

        rows = cursor.fetchall()

        print("Fetched:", len(rows))

        for row in rows:

            url = row[0]

            if url:
                bf.add(url)

        start_id = end_id + 1
    e=time.time()
    print("time:",e-s)
    cursor.close()
    conn.close()

    print("\nBloom Filter Ready!")


load_urls()

# Search URLs
while True:

    url = input("\nEnter URL: ")
    start = time.time()
    if url in bf:
        print("Possibly Exists")
    else:
        print("Definitely Not Exists")

    end = time.time()
    print("time",end - start)