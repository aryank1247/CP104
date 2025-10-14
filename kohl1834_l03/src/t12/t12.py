"""
-------------------------------------------------------
[This program writes values in specific formats and gets the total using output formatting]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-27"
-------------------------------------------------------
"""

# Imports
first = 100
second = 34
third = 933

# Calculate the total
total = first + second + third

# Print the values with formatted output
print("Values")
print(f"First:  {first:_>6}")
print(f"Second:  {second:_>6}")
print(f"Third:  {third:_>6}")
print(f"Total:  {total:_>6}")
