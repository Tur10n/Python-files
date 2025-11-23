import sys
print("Welcome to the ride!")

# here we have declared the height variable
height = int(input("Please type in your height: "))

if height < 120:
    print("Sorry but you cannot ride, you must be at least 120 cm tall!")
    sys.exit()
else:
    print("You are welcome to ride. ")

# here we have declared the age variable
age = int(input("Please type in your age: "))

# here are declared the price variation for the ride depending on age
child_price = 5
teen_price = 7
adult_price = 12
# if statement

if age < 12:
    ride_price = child_price
    print(f"The price for the ride is £{ride_price}")
elif age >= 18:
    ride_price = adult_price
    print(f"The price for the ride is £{ride_price}")
elif age >= 12 or age < 18:
    ride_price = teen_price
    print(f"The price for the ride is £{ride_price}")

# here we have declared the photos variable and calculating the price depending on the qty of photos
photos = int(input("How many photos would you like? "))
photo_price = 3
total_photo_price = photos * photo_price

# if statement
if photos >= 1:
    print(f"The price for the picture(s) is £{total_photo_price}")
else:
    print(f"The price for the ride only is £{ride_price}.")

# here is calculated the final bill for the ride and the photos together
final_bill = int(total_photo_price) + int(ride_price)

print(f"And your final bill is £{final_bill}")
print("""Thanks for coming, 
                    Hope to see you again.""")
# end