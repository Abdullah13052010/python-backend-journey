# Lesson 03 — if / elif / else

age = int(input("Enter your age: "))

if age >= 18:
    print("You're an adult")
else:
    print("You're a minor")


# Grade calculator
score = int(input("Enter your score: "))

if score > 100 or score < 0:
    print("Invalid score")
elif score >= 95:
    print("You got an A")
elif score >= 80:
    print("You got a B")
elif score >= 60:
    print("You got a C")
elif score >= 50:
    print("You got a D")
else:
    print("You failed")
