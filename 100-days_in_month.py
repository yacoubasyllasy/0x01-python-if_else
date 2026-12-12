#!/usr/bin/python3
year = 2024
month = 2
if month < 1 or month > 12:
    print("Invalid month")
elif month == 2:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("Days: 29")
    else:
        print("Days: 28")
elif month in (4, 6, 9, 11):
    print("Days: 30")
else:
    print("Days: 31")
