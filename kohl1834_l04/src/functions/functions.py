"""
-------------------------------------------------------
[Lab 4 Functions]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-10-01"
-------------------------------------------------------
"""


def circumference(radius):
    """
    -------------------------------------------------------
    Calculates and returns the circumference of a circle.
    Use: circ = circumference(radius)
    -------------------------------------------------------
    Parameters:
        radius - radius of a circle (float >= 0)
    Returns:
        circ - circumference of a circle (float)
    ------------------------------------------------------
    """
    if radius < 0:
        raise ValueError("Radius must be non-negative")

    circ = 2 * 3.14159 * radius
    return round(circ, 2)


import math

import math


def right_triangle(adjacent, opposite):
    """
    -------------------------------------------------------
    Calculates and returns the hypotenuse, perimeter, and
    area of a right triangle given two non-hypotenuse sides.
    Use: hyp, per, area = right_triangle(adjacent, opposite)
    -------------------------------------------------------
    Parameters:
        adjacent - length of one side of the right triangle (float > 0)
        opposite - length of the other side of the right triangle (float > 0)
    Returns:
        hyp - hypotenuse of the triangle (float)
        per - perimeter of the triangle (float)
        area - area of the triangle (float)
    -------------------------------------------------------
    """
    # Calculate the hypotenuse using Pythagoras' theorem
    hyp = math.sqrt(adjacent ** 2 + opposite ** 2)

    # Calculate the perimeter (sum of all sides)
    per = adjacent + opposite + hyp

    # Calculate the area (1/2 * base * height)
    area = (adjacent * opposite) / 2

    return hyp, per, area


def computer_costs(computer_cost, computers_bought, commission_percent):
    """
    -------------------------------------------------------
    Calculates the purchase costs of computers.
    Use: pre_commission_cost, total_cost = computer_costs(computer_cost,
        computers_bought, commission_percent)
    -------------------------------------------------------
    Parameters:
        computer_cost - cost per unit (float >= 0)
        computers_bought - number of units bought (int >= 0)
        commission_percent - wholesaler commission percentage (float >= 0)
    Returns:
        pre_commission_cost - total cost before commission (float)
        total_cost - total cost after adding commission (float)
    -------------------------------------------------------
    """
    # Calculate pre-commission cost
    pre_commission_cost = computer_cost * computers_bought

    # Calculate commission amount
    commission_amount = pre_commission_cost * (commission_percent / 100)

    # Calculate total cost
    total_cost = pre_commission_cost + commission_amount

    return pre_commission_cost, total_cost


def c_to_f(celsius):
    """
    -------------------------------------------------------
    Converts temperatures in celsius to fahrenheit.
    Use: fahrenheit = c_to_f(celsius)
    -------------------------------------------------------
    Parameters:
        celsius - temperature in celsius (int >= -273)
    Returns:
        fahrenheit - equivalent to celsius (float)
    -------------------------------------------------------
    """
    if celsius < -273:
        raise ValueError("Temperature cannot be below absolute zero (-273°C).")

    FAHRENHEIT = (celsius * 9 / 5) + 32
    return round(FAHRENHEIT, 2)

# functions.py


# Constants
SECONDS_IN_A_MINUTE = 60
SECONDS_IN_AN_HOUR = 3600
SECONDS_IN_A_DAY = 86400


def time_split(initial_seconds):
    """
    -------------------------------------------------------
    Converts total seconds into days, hours, minutes, and seconds.
    Use: days, hours, minutes, seconds = time_split(initial_seconds)
    -------------------------------------------------------
    Parameters:
        initial_seconds - time elapsed (int >= 0)
    Returns:
        days - number of days in initial_seconds (int)
        hours - remaining hours in initial_seconds (int)
        minutes - remaining minutes in initial_seconds (int)
        seconds - remaining seconds in initial_seconds (int)
    -------------------------------------------------------
    """
    # Calculate the number of days
    days = initial_seconds // SECONDS_IN_A_DAY
    remaining_seconds = initial_seconds % SECONDS_IN_A_DAY

    # Calculate the number of hours
    hours = remaining_seconds // SECONDS_IN_AN_HOUR
    remaining_seconds = remaining_seconds % SECONDS_IN_AN_HOUR

    # Calculate the number of minutes
    minutes = remaining_seconds // SECONDS_IN_A_MINUTE

    # Remaining seconds
    seconds = remaining_seconds % SECONDS_IN_A_MINUTE

    # Return days, hours, minutes, and seconds
    return days, hours, minutes, seconds

