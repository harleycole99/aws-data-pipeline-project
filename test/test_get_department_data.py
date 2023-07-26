from src.get_department_data import get_department_data
from unittest.mock import patch
import datetime

# tests for get_counter_party data
def test_should_return_a_dict():
    result = get_department_data()
    assert type(result) is dict


def test_should_have_a_key_of_data():
    result = get_department_data()
    assert 'data' in result


def test_data_key_should_contain_list_of_valid_dict_rows():
    result = get_department_data()['data']
    for row in result:
        assert 'department_id' in row
        assert 'department_name' in row
        assert 'location' in row
        assert 'manager' in row
        assert 'created_at' in row
        assert 'last_updated' in row

def test_data_for_correct_type():
    result = get_department_data()['data']
    for row in result:
        assert type(row['department_id']) is int 
        assert type(row['department_name']) is str
        assert type(row['location']) is str
        assert type(row['manager']) is str
        assert type(row['created_at']) is datetime.datetime
        assert type(row['last_updated']) is datetime.datetime
               