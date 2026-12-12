#!/usr/bin/python3
number = 2024
last = number % 10
if last > 5:
    print("The last digit of {} is {} and is greater than 5".format(
        number, last))
elif last == 5:
    print("The last digit of {} is {} and is equal to 5".format(
        number, last))
else:
    print("The last digit of {} is {} and is less than 5".format(
        number, last))
