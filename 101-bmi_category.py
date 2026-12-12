#!/usr/bin/python3
weight = 70
height = 1.75
bmi = weight / height ** 2
if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"
print(f"BMI: {bmi:.2f} ({category})")
