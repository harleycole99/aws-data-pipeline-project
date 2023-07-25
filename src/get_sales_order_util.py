import pg8000.native
import os
import json
from dotenv import load_dotenv

def get_sales_order_util():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(user, host=host, database=db, port=port, password=password)
    print(user)
    query = '''SELECT * FROM sales_order ORDER BY sales_order_id;'''

    rows = conn.run(query)
    print(rows)
    columns = conn.columns
    column_titles = [c['name'] for c in columns]
    list_of_sales_dictionaries = []

    for element in rows:
        sales_dictionary = {}
        i = 0
        for name in column_titles:
            sales_dictionary[name] = element[i]
            i += 1
        list_of_sales_dictionaries.append(sales_dictionary)
    print(list_of_sales_dictionaries)

    conn.close()

    get_sales_order_util()