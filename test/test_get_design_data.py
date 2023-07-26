from src.get_design_data import get_design_data
from unittest.mock import patch
import datetime


# tests for get_counter_party data
def test_should_return_a_dict():
    result = get_design_data()
    assert type(result) is dict


def test_should_have_a_key_of_data():
    result = get_design_data()
    assert 'data' in result


def test_data_key_should_contain_list_of_valid_dict_rows():
    result = get_design_data()['data']
    for row in result:
        assert 'design_id' in row
        assert 'created_at' in row
        assert 'last_updated' in row
        assert 'design_name' in row
        assert 'file_location' in row
        assert 'file_name' in row

def test_data_for_correct_type():
    result = get_design_data()['data']
    for row in result:
        assert type(row['design_id']) is int 
        assert type(row['created_at']) is datetime.datetime
        assert type(row['last_updated']) is datetime.datetime
        assert type(row['design_name']) is str
        assert type(row['file_location']) is str
        assert type(row['file_name']) is str
        
        