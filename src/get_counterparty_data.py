import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint


load_dotenv()


def get_counterparty_data():
    """A function to extract counterparty data from the totesys database.

    Column_names:   counterparty_id, counterparty_legal_name, legal_address_id, 
                    commercial_contact, delivery_contact, created_at, last_updated.

    Returns: a dict with key of data containing list of counterparty row dicts

    Example_return:
    ```py
    {'data':[
        {'commercial_contact': 'Micheal Toy',
        'counterparty_id': 1,
        'counterparty_legal_name': 'Fahey and Sons',
        'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'delivery_contact': 'Mrs. Lucy Runolfsdottir',
        'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'legal_address_id': 15},
        {'commercial_contact': 'Melba Sanford',
        'counterparty_id': 2,
        'counterparty_legal_name': 'Leannon, Predovic and Morar',
        'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'delivery_contact': 'Jean Hane III',
        'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'legal_address_id': 28},
        {'commercial_contact': 'Jane Wiza',
        'counterparty_id': 3,
        'counterparty_legal_name': 'Armstrong Inc',
        'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'delivery_contact': 'Myra Kovacek',
        'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
        'legal_address_id': 2}
        ]
    }
    ```
    """
    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")

    conn = pg8000.native.Connection(
        user, host=host, database=db, port=5432, password=password)

    query = '''SELECT * FROM counterparty;'''

    rows = conn.run(query)

    columns = conn.columns
    column_titles = [c['name'] for c in columns]

    counterparty_data = []

    for element in rows:
        counterparty_row = {}
        i = 0
        for name in column_titles:
            counterparty_row[name] = element[i]
            i += 1

        counterparty_data.append(counterparty_row)

    for element in counterparty_data:
        time1 = element['created_at']
        element['created_at'] = time1.strftime("%d/%m/%Y, %X:%f")
        time2 = element['last_updated']
        element['last_updated'] = time2.strftime("%d/%m/%Y, %X:%f")

    conn.close()
    print({'data': counterparty_data})
    return {'data': counterparty_data}
