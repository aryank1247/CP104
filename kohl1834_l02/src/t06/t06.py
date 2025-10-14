"""
-------------------------------------------------------
[program calculates your monthly payment for your mortgage]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-19"
-------------------------------------------------------
"""
# Imports

mortgage_principal = float(input("Enter mortgage principal: "))
num_years = int(input("Number of Years: "))
num_months = num_years*12
yearly_rate = float(input("Yearly interest rate(%): "))
yearly_rate = yearly_rate*0.01/12
monthly_payment = yearly_rate*(1+yearly_rate)**num_months
monthly_payment2 = (1+yearly_rate)**num_months-1
monthly_payment = mortgage_principal*(monthly_payment/monthly_payment2)

print(monthly_payment)
