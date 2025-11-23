"""
Create a program that:
Asks the user to input a number
Determines and prints whether the number is:
Positive, negative, or zero
Even or odd
A whole number (integer) or decimal
"""

number = float(input("Please enter an numder: " ))
print(f"You have entered", number)

if number > 0:
    print(f"The number {number} is positive")
    if number % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")
    if isinstance(number, int):
        print('The Number is a Integer!')
    else:
        print('The number is a Float!')
elif number < 0:
    print(f"The number {number} is negative")
    if number % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")
        if isinstance(number, int):
            print('The Number is a Integer!')
        else:
            print('The number is a Float!')
elif number == 0:
    print(f"The number is Zero")
else:
    print("Plese enter an valid number.")