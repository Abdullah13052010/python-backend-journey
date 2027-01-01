# Lesson 04 — while loops

# Countdown
number = 10

while number >= 1:
    print(number)
    number = number - 1

print("Go!")


# Repeat a message 1,000 times
number = 1

while number <= 1000:
    print("Sorry")
    number = number + 1

print("Finished")


# Check whether a number is negative, positive, or zero (3 attempts)
attempts = 3

while attempts > 0:
    number = int(input("Enter a number: "))
    attempts = attempts - 1

    if number < 0:
        print("Number is negative")
    elif number >= 1:
        print("Number is positive")
    else:
        print("Number is zero")

print("All attempts are done")
