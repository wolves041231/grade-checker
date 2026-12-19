name = input("Name: ")
score = int(input("Score: "))

if 0 <= score <= 100:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print(f"{name} scored {score} with grade {grade}")
else:
    print("Invalid score")