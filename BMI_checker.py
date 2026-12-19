weight = float(input("Weight(kg): "))
height = float(input("Height(m): "))

if weight > 0 and height > 0:
    bmi = round(weight / (height ** 2), 1)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    print(f"Your BMI is {bmi:.1f} ({category})")
else:
    print("Invalid input")
    