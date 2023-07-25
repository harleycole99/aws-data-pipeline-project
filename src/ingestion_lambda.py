import pg8000.native
import os
from dotenv import load_dotenv

load_dotenv()


user = os.getenv("PGUSER")
host = os.getenv("PGURL")
db = os.getenv("PGDATABASE")
password = os.getenv("PGPASSWORD")


conn = pg8000.native.Connection(user, host=host, database=db, port=5432, password=password)



