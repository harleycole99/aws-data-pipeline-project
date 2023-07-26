from src.get_transaction_data import get_transaction_data
from unittest.mock import patch
import datetime


# tests for get_counter_party data
def test_should_return_a_dict():
    result = get_transaction_data()
    assert type(result) is dict


def test_should_have_a_key_of_data():
    result = get_transaction_data()
    assert 'data' in result


def test_data_key_should_contain_list_of_valid_dict_rows():
    result = get_transaction_data()['data']
    for row in result:
        assert 'transaction_id' in row
        assert 'transaction_type' in row
        assert 'sales_order_id' in row
        assert 'purchase_order_id' in row
        assert 'created_at' in row
        assert 'last_updated' in row

def test_data_for_correct_type():
    result = get_transaction_data()['data']
    for row in result:
        assert type(row['transaction_id']) is int 
        assert type(row['transaction_type']) is str
        assert type(row['sales_order_id']) is int or type(None)
        assert type(row['purchase_order_id']) is int or type(None)
        assert type(row['created_at']) is datetime.datetime
        assert type(row['last_updated']) is datetime.datetime
        
