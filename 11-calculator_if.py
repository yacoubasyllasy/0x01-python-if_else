#!/usr/bin/python3
a = 12
op = "+"
b = 5
if op == "+":
    print("{} {} {} = {}".format(a, op, b, a + b))
elif op == "-":
    print("{} {} {} = {}".format(a, op, b, a - b))
elif op == "*":
    print("{} {} {} = {}".format(a, op, b, a * b))
elif op == "/":
    if b == 0:
        print("Error: division by zero")
    else:
        print("{} {} {} = {}".format(a, op, b, a / b))
else:
    print("Error: unknown operator")
