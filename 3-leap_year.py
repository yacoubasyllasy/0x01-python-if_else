#!/usr/bin/python3
year = 2024
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("{} is a leap year".format(year))
else:
    print("{} is not a leap year".format(year))
