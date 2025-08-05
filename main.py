print("Enter a 3 digit number in the inputs below. This program will tell you if your number is an Armstrong Number.")
a = int(input("Enter the first digit of your three-digit number."))
b = int(input("Enter the second digit of your three-digit number."))
c = int(input("Enter the third digit of your three-digit number."))
d = (a, b, c)
d = str(d)
if (a * a * a) + (b * b * b) + (c * c * c) == d:
    print("Your number is an Armstrong Number.")
else:
    print("Your number is not an Amrstrong Number.")