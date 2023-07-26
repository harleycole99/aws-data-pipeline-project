from src.get_staff_data import get_staff_data

# tests for get_staff_data
def test_should_return_a_dict():
    result = get_staff_data()
    assert type(result) is dict

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_staff_data()
    print(result)
    for currency in result['data']:
        if all(key in currency for key in ('staff_id', 'first_name', 'last_name', 'department_id', 'email_address', 'created_at', 'last_updated')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_staff_id():
    expected = "Correct Order"
    result = get_staff_data()
    x = result['data'][0]["staff_id"]
    for currency in result['data']:
        if currency["staff_id"] >= x:
            checker = "Correct Order"
            x = currency["staff_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_staff_data()
    for value in function['data']:
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings