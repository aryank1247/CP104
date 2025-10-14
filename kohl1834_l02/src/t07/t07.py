"""
-------------------------------------------------------
[program calculates number of flyers each volunteer distributes and how many are left]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-19"
-------------------------------------------------------
"""
# Imports
num_flyers = int(input("Enter number of flyers"))
num_volunteers = int(input("Enter number of volunteers"))
flyers_each = num_flyers//num_volunteers
flyers_left = num_flyers % num_volunteers

print(flyers_each)
print(flyers_left)
