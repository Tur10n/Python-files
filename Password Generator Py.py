import random

animals = ['cat', 'dog', 'lion', 'tiger', 'elephant', 'monkey', 'giraffe', 'zebra', 'hippopotamus', 'crocodile']
colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'pink', 'black', 'white', 'gray']
special_chars = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']

# Generate random animal name, color, and numbers
animal_name = random.choice(animals)
color_name = random.choice(colors)
number1 = random.randint(1, 10)
number2 = random.randint(1, 10)

# Generate random special characters
special_char1 = random.choice(special_chars)
special_char2 = random.choice(special_chars)

# Construct the password
password = f"{animal_name}{color_name}{number1}{number2}{special_char1}{special_char2}"

print("Your random password is:", password)