import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()


user = os.getenv("PGUSER")
host = os.getenv("PGURL")
db = os.getenv("PGDATABASE")
password = os.getenv("PGPASSWORD")


conn = pg8000.native.Connection(user, host=host, database=db, port=5432, password=password)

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
    try:
        query = '''SELECT * FROM counterparty;'''

        result = conn.run(query)

        counterparty_data = []
        for row in result: 
            counterparty_data.append({
                'counterparty_id' : row[0],
                'counterparty_legal_name' : row[1],
                'legal_address_id' : row[2],
                'commercial_contact' : row[3],
                'delivery_contact' : row[4],
                'created_at' : row[5],
                'last_updated' : row[6]
            })
        return {'data': counterparty_data}
    except:
        pass
