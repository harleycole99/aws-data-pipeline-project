from src.get_payment_type_data import get_payment_type_data
from unittest.mock import patch
import datetime

# tests for get_payment_type data


def test_should_return_a_dict():
    result = get_payment_type_data()
    assert type(result) is dict


def test_should_have_a_key_of_data():
    result = get_payment_type_data()
    assert 'data' in result


def test_data_key_should_contain_list_of_valid_dict_rows():
    result = get_payment_type_data()['data']
    for row in result:
        assert 'payment_type_id' in row
        assert 'payment_type_name' in row
        assert 'created_at' in row
        assert 'last_updated' in row


def test_data_should_look_correct():
    result = get_payment_type_data()['data']
    for row in result:
        assert type(row['payment_type_id']) is int
        assert type(row['payment_type_name']) is str
        assert type(row['created_at']) is datetime.datetime
        assert type(row['last_updated']) is datetime.datetime
