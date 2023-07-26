import pg8000.native
import os
import json
from dotenv import load_dotenv
from pprint import pprint

def get_sales_order_util():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(user, host=host, database=db, port=port, password=password)
    query = '''SELECT * FROM sales_order ORDER BY sales_order_id;'''

    rows = conn.run(query)
    columns = conn.columns
    column_titles = [c['name'] for c in columns]
    print(column_titles)
    list_of_sales_dictionaries = []

    for element in rows:
        sales_dictionary = {}
        i = 0
        for name in column_titles:
            sales_dictionary[name] = element[i]
            i += 1
        list_of_sales_dictionaries.append(sales_dictionary)

    conn.close()

    for sales in list_of_sales_dictionaries:
        time1 = sales["created_at"]
        time2 = sales["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        sales["created_at"] = new_date1
        sales["last_updated"] = new_date2

    return {'data': list_of_sales_dictionaries}

# get_sales_order_util()