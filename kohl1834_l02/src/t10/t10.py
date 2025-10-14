"""
-------------------------------------------------------
[program calculates the cost of your tip and tax and your total for your meal]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-19"
-------------------------------------------------------
"""
# Imports
cost_meal = float(input("Cost of meal:"))
tax = float(input("Tax %: "))
tip = float(input("Tip %: "))
tax = tax*0.01
tip = tip*0.01
tax = cost_meal*tax
tip = cost_meal*tip
total = cost_meal+tax+tip
print("Cost of Meal: ")
print("Subtotal: $", cost_meal)
print("tax: $", tax)
print("tip: $", tip)
print("-----------------")
print("Total: $", total)
