"""
-------------------------------------------------------
[This program divides a number of flyers evenly amongst delivery
people for distribution.]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-29"
-------------------------------------------------------
"""
# Imports

flyers = int(input("Number of flyers: "))
people = int(input("Number of delivery people: "))
flyers_per_person = int(flyers / people)
flyers_left_over = flyers % people

print(f"""Flyers per delivery person: {flyers_per_person}
Flyers left over: {flyers_left_over}""")
