import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint


load_dotenv()


def get_transaction_data():
    """A function to extract transaction data from the totesys database.

    Column_names:   transaction_id, transaction_type, sales_order_id, 
                    purchase_order_id, created_at, last_updated.

    Returns: a dict with key of data containing list of counterparty row dicts

    Example_return:
    ```py

    ```
    """
    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")

    conn = pg8000.native.Connection(
        user, host=host, database=db, port=5432, password=password)

    query = '''SELECT * FROM transaction;'''

    rows = conn.run(query)

    columns = conn.columns
    column_titles = [c['name'] for c in columns]

    transaction_data = []

    for element in rows:
        transaction_row = {}
        i = 0
        for name in column_titles:
            transaction_row[name] = element[i]
            i += 1

        transaction_data.append(transaction_row)

    for element in transaction_data:
        time1 = element['created_at']
        element['created_at'] = time1.strftime("%d/%m/%Y, %X:%f")
        time2 = element['last_updated']
        element['last_updated'] = time2.strftime("%d/%m/%Y, %X:%f")

    conn.close()
    return {'data': transaction_data}
