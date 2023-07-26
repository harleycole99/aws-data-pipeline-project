import pg8000.native
import os
from dotenv import load_dotenv

def get_purchase_order_data():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(user, host=host, database=db, port=port, password=password)
    print(user)
    query = '''SELECT * FROM purchase_order ORDER BY purchase_order_id;'''

    rows = conn.run(query)
    columns = conn.columns
    column_titles = [c['name'] for c in columns]
    list_of_purchase_order_dictionaries = []

    for element in rows:
        purchase_order_dictionary = {}
        i = 0
        for name in column_titles:
            purchase_order_dictionary[name] = element[i]
            i += 1
        list_of_purchase_order_dictionaries.append(purchase_order_dictionary)
    print(list_of_purchase_order_dictionaries)

    conn.close()

    for purchase in list_of_purchase_order_dictionaries:
        time1 = purchase["created_at"]
        time2 = purchase["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        purchase["created_at"] = new_date1
        purchase["last_updated"] = new_date2

    return {'data': list_of_purchase_order_dictionaries}

