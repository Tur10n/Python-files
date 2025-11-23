import random

print(random.randint(1, 100))
if random.randint(1, 100) % 2 == 0:
    print("The number is even")
else:
    print("The number is odd") 
even_number = random.randint(1, 100)
while even_number % 2 != 0:
    even_number = random.randint(1, 100)
print(f"The even number is: {even_number}")

