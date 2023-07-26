from src.get_purchase_order_data import get_purchase_order_data

# tests for get_payment_data
def test_should_return_a_dict():
    result = get_purchase_order_data()
    assert type(result) is dict

def test_dictionary_should_have_all_required_keys():
    expected = 'keys are present'
    result = get_purchase_order_data()
    print(result)
    for purchase in result['data']:
        if all(key in purchase for key in ('purchase_order_id', 'staff_id', 'counterparty_id', 'item_code', 'item_quantity', 'created_at', 'last_updated', 'item_unit_price', 'currency_id', 'agreed_delivery_date', 'agreed_payment_date', 'agreed_delivery_location_id')):
            are_keys_present = "keys are present"
        else:
            are_keys_present = 'keys are not present'
            break
    assert expected == are_keys_present

def test_dictionary_should_be_ordered_by_purchase_order_id():
    expected = "Correct Order"
    result = get_purchase_order_data()
    x = result['data'][0]["purchase_order_id"]
    for purchase in result['data']:
        if purchase["purchase_order_id"] >= x:
            checker = "Correct Order"
            x = purchase["purchase_order_id"]
        else:
            checker = 'Incorrect Order'
            break
    assert expected == checker

def test_created_at_and_last_updated_should_be_strings():
    expected = 'yes'
    function = get_purchase_order_data()
    for value in function['data']:
        if type(value['created_at']) == str and type(value['last_updated']) == str:
            are_dates_strings = 'yes'
        else:
            are_dates_strings = 'no'
            break
    assert expected == are_dates_strings