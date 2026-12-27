# Write a Python program to get a number from the user and check whether it is positive, negative, or equal to zero.
num = int (input("Enter a number: "))
if (num>0):
    print(f"{num} is postive.")
elif(num<0):
    print(f"{num} is negative.")
else:
    print(f"{num} is equal to zero.")
