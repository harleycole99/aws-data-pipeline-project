import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint


load_dotenv()


def get_department_data():
    """ A function to extract department data from the totesys database.

    Column_names:   department_id, department_name, location, manager,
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

    query = '''SELECT * FROM department;'''

    rows = conn.run(query)

    columns = conn.columns
    column_titles = [c['name'] for c in columns]

    department_data = []

    for element in rows:
        department_row = {}
        i = 0
        for name in column_titles:
            department_row[name] = element[i]
            i += 1

        department_data.append(department_row)

    for element in department_data:
        time1 = element['created_at']
        element['created_at'] = time1.strftime("%d/%m/%Y, %X:%f")
        time2 = element['last_updated']
        element['last_updated'] = time2.strftime("%d/%m/%Y, %X:%f")

    conn.close()
    return {'data': department_data}
