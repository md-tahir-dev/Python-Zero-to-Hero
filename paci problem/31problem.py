# Write a Python program to get a number from the user and check whether it is divisible by 5 and 6.
num = int (input("Enter a number: "))
if (num%5==0)and(num%6==0):
    print("it is divisible by 5 and 6.")
else:
    print("it is not divisible by 5 and 6.")