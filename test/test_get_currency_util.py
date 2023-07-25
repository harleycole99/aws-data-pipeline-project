from src.get_currency_util import get_currency_util

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_currency_util()
    print(result)
    for currency in result['data']:
        if all(key in currency for key in ('currency_id', 'currency_code', 'created_at', 'last_updated')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_currency_id():
    expected = "Correct Order"
    result = get_currency_util()
    x = result['data'][0]["currency_id"]
    for currency in result['data']:
        if currency["currency_id"] >= x:
            checker = "Correct Order"
            x = currency["currency_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_currency_util()
    for value in function['data']:
        print(type(value['created_at']))
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings

