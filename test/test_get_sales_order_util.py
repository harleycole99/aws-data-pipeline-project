from src.get_sales_order_util import get_sales_order_util

def test_should_return_a_dict():
    result = get_sales_order_util()
    assert type(result) is dict

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_sales_order_util()
    for currency in result['data']:
        if all(key in currency for key in ('sales_order_id', 'created_at', 'last_updated', 'design_id', 'staff_id', 'counterparty_id', 'units_sold', 'unit_price', 'currency_id', 'agreed_delivery_date', 'agreed_payment_date', 'agreed_delivery_location_id')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_sales_order_id():
    expected = "Correct Order"
    result = get_sales_order_util()
    x = result['data'][0]["sales_order_id"]
    for currency in result['data']:
        if currency["sales_order_id"] >= x:
            checker = "Correct Order"
            x = currency["sales_order_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_sales_order_util()
    for value in function['data']:
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings