import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint


load_dotenv()


def get_payment_type_data():
    """ A function to extract payment_type_data data from the totesys database.

    Column_names:   payment_type_id, payment_type_name,
                    created_at, last_updated.

    Returns: a dict with key of data containing list of department row dicts

    Example_return:    


    """

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")

    conn = pg8000.native.Connection(
        user, host=host, database=db, port=5432, password=password)

    query = '''SELECT * FROM payment_type;'''

    rows = conn.run(query)

    columns = conn.columns
    column_titles = [c['name'] for c in columns]

    payment_type_data = []

    for element in rows:
        payment_type_row = {}
        i = 0
        for name in column_titles:
            payment_type_row[name] = element[i]
            i += 1

        payment_type_data.append(payment_type_row)

    for element in payment_type_data:
        time1 = element['created_at']
        element['created_at'] = time1.strftime("%d/%m/%Y, %X:%f")
        time2 = element['last_updated']
        element['last_updated'] = time2.strftime("%d/%m/%Y, %X:%f")

    conn.close()
    return {'data': payment_type_data}
