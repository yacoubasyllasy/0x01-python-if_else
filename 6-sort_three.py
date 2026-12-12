#!/usr/bin/python3
a = 3
b = 1
c = 2
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a
print("{} {} {}".format(a, b, c))
