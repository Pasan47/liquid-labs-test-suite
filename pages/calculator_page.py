from playwright.sync_api import Page, expect
import re;
class RepaymentCalculatorPage:
    def __init__(self,page:Page):
        self.page = page
        self.loan_amount_input = page.locator("#cloanamount")
        self.interest_rate_input = page.locator("#cinterestrate")
        self.years_input = page.locator("#cyears")
        self.months_input = page.locator("#cmonths")
        self.calculate_button = page.locator("input[value='Calculate']")
        #Selectors for the results  
        self.monthly_payment_result = page.locator("tr").filter(has_text="Pay back every month").locator("td").last
        self.total_payment_result = page.locator("tr").filter(has_text= re.compile(r"Total of .* loan payments")).locator("td").last
        self.total_interest_result = page.locator("tr").filter(has_text="Interest").locator("td").last  
    def navigate(self):
        self.page.goto("https://www.calculator.net/repayment-calculator.html?cloanamount=10%2C000&cinterestrate=10&ccompound=monthly&cpayback=month&cpaybackway=t&cyears=5&cmonths=0&cpaybackwayamount=200&printit=0&x=Calculate#payment-result")

    def fill_loan_details(self,amount: str, rate:str , years:str , months:str):
        self.loan_amount_input.fill(amount)
        self.interest_rate_input.fill(rate)
        self.years_input.fill(years) 
        self.months_input.fill(months)  # Assuming you want to fill months as well, you can modify this as needed

    def click_calculate(self):
        self.calculate_button.click()
    
    def get_monthly_payment(self) -> str:
        return self.monthly_payment_result.inner_text()
    
    def getTotalPayment(self) -> str:
        return self.total_payment_result.inner_text()
    
    def get_interest_payment(self) -> str:
        return self.total_interest_result.inner_text()
    