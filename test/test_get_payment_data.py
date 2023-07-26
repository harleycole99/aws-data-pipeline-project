from src.get_payment_data import get_payment_data

# tests for get_payment_data
def test_should_return_a_dict():
    result = get_payment_data()
    assert type(result) is dict

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_payment_data()
    for payment in result['data']:
        if all(key in payment for key in ('payment_id', 'transaction_id', 'counterparty_id', 'payment_amount', 'currency_id', 'created_at', 'last_updated', 'payment_type_id', 'paid', 'payment_date', 'company_ac_number', 'counterparty_ac_number')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_payment_id():
    expected = "Correct Order"
    result = get_payment_data()
    x = result['data'][0]["payment_id"]
    for payment in result['data']:
        if payment["payment_id"] >= x:
            checker = "Correct Order"
            x = payment["payment_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_payment_data()
    for value in function['data']:
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings
