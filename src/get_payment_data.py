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
    print(user)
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
    print(list_of_payment_dictionaries)

    conn.close()
    return {'data': list_of_payment_dictionaries}

