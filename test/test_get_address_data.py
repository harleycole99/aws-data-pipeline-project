from src.get_address_data import get_address_data

# tests for get_address_data
def test_should_return_a_dict():
    result = get_address_data()
    assert type(result) is dict

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_address_data()
    print(result)
    for address in result['data']:
        if all(key in address for key in ('address_id', 'address_line_1', 'address_line_2', 'district', 'city', 'postal_code', 'country', 'phone', 'created_at', 'last_updated')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_address_id():
    expected = "Correct Order"
    result = get_address_data()
    x = result['data'][0]["address_id"]
    for address in result['data']:
        if address["address_id"] >= x:
            checker = "Correct Order"
            x = address["address_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_address_data()
    for value in function['data']:
        print(type(value['created_at']))
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings