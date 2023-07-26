import pg8000.native
import os
from dotenv import load_dotenv
from pprint import pprint


load_dotenv()


def get_design_data():
    """A function to extract design data from the totesys database.

    Column_names:   design_id, created_at, last_update, design_name, file_location, file_name.

    Returns: a dict with key of data containing list of design row dicts

    Example_return:

    """

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")

    conn = pg8000.native.Connection(
        user, host=host, database=db, port=5432, password=password)

    query = '''SELECT * FROM design;'''

    rows = conn.run(query)

    columns = conn.columns
    column_titles = [c['name'] for c in columns]

    design_data = []

    for element in rows:
        design_row = {}
        i = 0
        for name in column_titles:
            design_row[name] = element[i]
            i += 1

        design_data.append(design_row)

    for element in design_data:
        time1 = element['created_at']
        element['created_at'] = time1.strftime("%d/%m/%Y, %X:%f")
        time2 = element['last_updated']
        element['last_updated'] = time2.strftime("%d/%m/%Y, %X:%f")

    conn.close()
    return {'data': design_data}
