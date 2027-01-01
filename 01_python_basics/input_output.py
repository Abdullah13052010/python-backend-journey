# Lesson 02 — input() and type conversion

# input() returns text (str) by default.
age = input("Enter your age: ")
print("Your age is", age)
print(type(age))

# int() converts the input to an integer.
age = int(input("Enter your age: "))
print(age + 1)
print(type(age))

# User information mini-task
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello", name)
print("Your current age is", age)
print("In five years you will be", age + 5)
