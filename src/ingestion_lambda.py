import logging
import boto3
import os
from boto3.exceptions import ClientError
from get_counterparty_data import get_counterparty_data
from pprint import pprint

counterparty_data = get_counterparty_data()


def upload_file_to_s3(file_name, bucket, key):
    # Upload the file
    s3_client = boto3.client("s3")
    try:
        response = s3_client.put_object(file_name=file_name, bucket=bucket, key=key)
    except ClientError as e:
        logging.error(e)
        return False
    return True


def ingestion_lambda():
    upload_file_to_s3(
        "${path.module}/../src/test.txt",
        "ingestion-bucket-1158020804995033",
        "counterparty_data9878",
    )
