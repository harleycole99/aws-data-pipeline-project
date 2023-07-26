import pg8000.native
import os
import json
from dotenv import load_dotenv
from pprint import pprint


def get_currency_util():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(
        user, host=host, database=db, port=port, password=password
    )

    query = """SELECT * FROM currency ORDER BY currency_id;"""

    rows = conn.run(query)
    columns = conn.columns
    column_titles = [c["name"] for c in columns]
    list_of_currency_dictionaries = []

    for element in rows:
        currency_dictionary = {}
        i = 0
        for name in column_titles:
            currency_dictionary[name] = element[i]
            i += 1
        list_of_currency_dictionaries.append(currency_dictionary)

    conn.close()

    for currency in list_of_currency_dictionaries:
<<<<<<< HEAD
        time1 = currency["created_at"]
        time2 = currency["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        currency["created_at"] = new_date1
        currency["last_updated"] = new_date2

    return {"data": list_of_currency_dictionaries}
=======
        time1 = currency['created_at']
        time2 = currency['last_updated']
        new_date1 = time1.strftime('%d/%m/%Y, %X:%f')
        new_date2 = time2.strftime('%d/%m/%Y, %X:%f')
        currency['created_at'] = new_date1
        currency['last_updated'] = new_date2

  
    return {'data': list_of_currency_dictionaries}
>>>>>>> 67274be0886bb5e6a4c80181a62f9f52f8bcfe10


get_currency_util()
