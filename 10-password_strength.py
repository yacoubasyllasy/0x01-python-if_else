#!/usr/bin/python3
password = "Atelier2024!"
if len(password) < 8:
    strength = "weak"
elif password.isalpha() or password.isdigit():
    strength = "medium"
else:
    strength = "strong"
print("Password strength: {}".format(strength))
