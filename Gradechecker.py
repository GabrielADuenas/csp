print("Grade Checker")

grade = float(input("Enter your test score: "))

if grade >= 90 :
    print("A or maybe error??")
elif grade < 90 and grade >= 80:
    print("You got a B")
elif grade < 80 and grade >= 70: 
    print("You got a C")
elif grade < 70 and grade >= 60:
    print("")
elif grade < 60:
    print("You got an F")
else:
    print("Error")