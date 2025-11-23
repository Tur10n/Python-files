print("Welcome to our Magic Maths Project")
print("____________________________________")
age = int(input("Please enter your age: "))
myDOB = int(input("Please enter you DOB: "))
month = int(input("Please enter the month you were born: "))
year = int(input("Please enter the last two digits of the year you were born: "))
MagicMaths = (age + month) * year - myDOB
print(f"The Magic Maths Number is: {MagicMaths}")
if MagicMaths < 100:
   print("MagicMaths is category A")
else: print("MagicMaths is category B")
