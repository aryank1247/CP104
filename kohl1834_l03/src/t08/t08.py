"""
-------------------------------------------------------
[user will find out the total amount of cubic meter of material they will use]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-27"
-------------------------------------------------------
"""
# Imports
dirt = float(input("Enter amount of dirt (m^3):"))
gravel = float(input("Enter amount of gravel (m^3):"))
sand = float(input("Enter amount of sand (m^3):"))
total = dirt + gravel + sand
print()
print("Material         Cubic Metre")
print(f"Dirt              {dirt: 6.1f}")
print(f"Gravel            {gravel: 6.1f}")
print(f"Sand              {sand: 6.1f}")
print(f"Total             {total: 6.1f}")
