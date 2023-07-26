import pg8000.native
import os
import json
from dotenv import load_dotenv

def get_payment_data():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(user, host=host, database=db, port=port, password=password)
    query = '''SELECT * FROM payment ORDER BY payment_id;'''

    rows = conn.run(query)
    columns = conn.columns
    column_titles = [c['name'] for c in columns]
    list_of_payment_dictionaries = []

    for element in rows:
        payment_dictionary = {}
        i = 0
        for name in column_titles:
            payment_dictionary[name] = element[i]
            i += 1
        list_of_payment_dictionaries.append(payment_dictionary)

    conn.close()

    for payment in list_of_payment_dictionaries:
        time1 = payment["created_at"]
        time2 = payment["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        payment["created_at"] = new_date1
        payment["last_updated"] = new_date2

    return {'data': list_of_payment_dictionaries}

