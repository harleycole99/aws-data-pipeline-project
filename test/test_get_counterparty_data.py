from src.get_counterparty_data import get_counterparty_data
from unittest.mock import patch
import datetime

test_data = [[1,
  'Fahey and Sons',
  15,
  'Micheal Toy',
  'Mrs. Lucy Runolfsdottir',
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000)],
 [2,
  'Leannon, Predovic and Morar',
  28,
  'Melba Sanford',
  'Jean Hane III',
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000)],
 [3,
  'Armstrong Inc',
  2,
  'Jane Wiza',
  'Myra Kovacek',
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
  datetime.datetime(2022, 11, 3, 14, 20, 51, 563000)]]

columns = [{'column_attrnum': 1,
  'format': 0,
  'name': 'counterparty_id',
  'table_oid': 16478,
  'type_modifier': -1,
  'type_oid': 23,
  'type_size': 4},
 {'column_attrnum': 2,
  'format': 0,
  'name': 'counterparty_legal_name',
  'table_oid': 16478,
  'type_modifier': -1,
  'type_oid': 25,
  'type_size': -1},
 {'column_attrnum': 3,
  'format': 0,
  'name': 'legal_address_id',
  'table_oid': 16478,
  'type_modifier': -1,
  'type_oid': 23,
  'type_size': 4},
 {'column_attrnum': 4,
  'format': 0,
  'name': 'commercial_contact',
  'table_oid': 16478,
  'type_modifier': -1,
  'type_oid': 25,
  'type_size': -1},
 {'column_attrnum': 5,
  'format': 0,
  'name': 'delivery_contact',
  'table_oid': 16478,
  'type_modifier': -1,
  'type_oid': 25,
  'type_size': -1},
 {'column_attrnum': 6,
  'format': 0,
  'name': 'created_at',
  'table_oid': 16478,
  'type_modifier': 3,
  'type_oid': 1114,
  'type_size': 8},
 {'column_attrnum': 7,
  'format': 0,
  'name': 'last_updated',
  'table_oid': 16478,
  'type_modifier': 3,
  'type_oid': 1114,
  'type_size': 8}]

# tests for get_counter_party data
def test_should_return_a_dict():
    result = get_counterparty_data()
    assert type(result) is dict


def test_should_have_a_key_of_data():
    result = get_counterparty_data()
    assert 'data' in result


def test_data_key_should_contain_list_of_valid_dict_rows():
    result = get_counterparty_data()['data']
    for row in result:
        assert 'counterparty_id' in row
        assert 'counterparty_legal_name' in row
        assert 'legal_address_id' in row
        assert 'commercial_contact' in row
        assert 'delivery_contact' in row
        assert 'created_at' in row
        assert 'last_updated' in row

# @patch('src.get_counterparty_data.pg8000.native.Connection')
# def test_data_should_be_in_the_correct_format(mock):
#     mock.run.return_value = test_data
#     assert get_counterparty_data() == {'data':[{'commercial_contact': 'Micheal Toy',
#   'counterparty_id': 1,
#   'counterparty_legal_name': 'Fahey and Sons',
#   'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'delivery_contact': 'Mrs. Lucy Runolfsdottir',
#   'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'legal_address_id': 15},
#  {'commercial_contact': 'Melba Sanford',
#   'counterparty_id': 2,
#   'counterparty_legal_name': 'Leannon, Predovic and Morar',
#   'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'delivery_contact': 'Jean Hane III',
#   'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'legal_address_id': 28},
#  {'commercial_contact': 'Jane Wiza',
#   'counterparty_id': 3,
#   'counterparty_legal_name': 'Armstrong Inc',
#   'created_at': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'delivery_contact': 'Myra Kovacek',
#   'last_updated': datetime.datetime(2022, 11, 3, 14, 20, 51, 563000),
#   'legal_address_id': 2}]}

