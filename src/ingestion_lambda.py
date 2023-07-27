import logging
import boto3
import os
from boto3.exceptions import ClientError
from get_counterparty_data import get_counterparty_data
from pprint import pprint


import pg8000.native
import os
import json
from dotenv import load_dotenv


def get_address_data():
    load_dotenv()

    user = os.getenv("PGUSER")
    host = os.getenv("PGURL")
    db = os.getenv("PGDATABASE")
    password = os.getenv("PGPASSWORD")
    port = os.getenv("PGPORT")
    conn = pg8000.native.Connection(
        user, host=host, database=db, port=port, password=password
    )
    print(user)
    query = """SELECT * FROM address ORDER BY address_id;"""

    rows = conn.run(query)
    print(rows)
    columns = conn.columns
    column_titles = [c["name"] for c in columns]
    list_of_address_dictionaries = []

    for element in rows:
        address_dictionary = {}
        i = 0
        for name in column_titles:
            address_dictionary[name] = element[i]
            i += 1
        list_of_address_dictionaries.append(address_dictionary)
    print(list_of_address_dictionaries)

    conn.close()

    for address in list_of_address_dictionaries:
        time1 = address["created_at"]
        time2 = address["last_updated"]
        new_date1 = time1.strftime("%d/%m/%Y, %X:%f")
        new_date2 = time2.strftime("%d/%m/%Y, %X:%f")
        address["created_at"] = new_date1
        address["last_updated"] = new_date2

    return {"data": list_of_address_dictionaries}


# with open(FILE_LOCATION, "rb") as data:
#     s3.upload_fileobj(data, BUCKET_NAME, FILE_NAME)


def ingestion_lambda():
    s3_client = boto3.client("s3")
    try:
        with open("${path.module}/../src/test.txt", "rb") as data:
            s3_client.put_object(
                Bucket="ingestion-bucket-1158020804995033",
                Key="test",
                Body=data,
            )
    except ClientError as e:
        logging.error(e)
        return False
    return True


# test
