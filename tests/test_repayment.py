import pytest
import json
from pages.calculator_page import RepaymentCalculatorPage

def load_test_data():
    with open ('data/test_data.json','r') as f:
        return json.load(f)

@pytest.mark.parametrize("test_case",load_test_data())
def test_calculate_monthly_payment(page,test_case):
    calculator = RepaymentCalculatorPage(page)
    calculator.navigate()
    #Act
    calculator.fill_loan_details(test_case["loan_amount"], test_case["interest"],test_case["years"],test_case["months"])  # Assuming you want to fill months as well, you can modify this as needed
    # ... set term if applicable
    calculator.click_calculate()
    actual_payment_raw = calculator.get_monthly_payment()
    actual_payment = actual_payment_raw.replace('$', '').replace(',', '').strip()

    actual_total_raw = calculator.getTotalPayment()
    actual_total = actual_total_raw.replace('$', '').replace(',', '').strip()

    actual_interest_raw = calculator.get_interest_payment()
    actual_interest = actual_interest_raw.replace('$', '').replace(',', '').strip()
    #Assert
    assert actual_payment == test_case["expected_monthly"] 
    f"Expected monthly payment: {test_case['expected_monthly']}, but got: {actual_payment}"

    #assert actual_payment == test_case["expected_monthly"] 
    #f"Expected monthly payment: {test_case['expected_monthly']}, but got: {actual_payment}"

    assert actual_total == test_case["actual_total"] 
    f"Expected total payment: {test_case['actual_total']}, but got: {actual_total}"

    assert actual_interest == test_case["actual_interest"] 
    f"Expected total interest: {test_case['actual_interest']}, but got: {actual_interest}"