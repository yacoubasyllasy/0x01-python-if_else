#!/usr/bin/python3
a = 4
b = 9
c = 6
if a >= b and a >= c:
    biggest = a
elif b >= c:
    biggest = b
else:
    biggest = c
print("Max: {}".format(biggest))
