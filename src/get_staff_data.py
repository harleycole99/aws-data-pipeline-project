import pg8000.native
import os
import json
from dotenv import load_dotenv

def get_staff_data():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(user, host=host, database=db, port=port, password=password)
    print(user)
    query = '''SELECT * FROM staff ORDER BY staff_id;'''

    rows = conn.run(query)
    columns = conn.columns
    column_titles = [c['name'] for c in columns]
    list_of_staff_dictionaries = []

    for element in rows:
        staff_dictionary = {}
        i = 0
        for name in column_titles:
            staff_dictionary[name] = element[i]
            i += 1
        list_of_staff_dictionaries.append(staff_dictionary)
    print(list_of_staff_dictionaries)

    conn.close()

    for staff in list_of_staff_dictionaries:
        time1 = staff["created_at"]
        time2 = staff["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        staff["created_at"] = new_date1
        staff["last_updated"] = new_date2

    return {'data': list_of_staff_dictionaries}

