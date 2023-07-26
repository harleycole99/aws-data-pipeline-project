import logging
import boto3
import os
from boto3.exceptions import ClientError
from get_counterparty_data import get_counterparty_data
from pprint import pprint


counterparty_data = get_counterparty_data()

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


ingestion_lambda()
