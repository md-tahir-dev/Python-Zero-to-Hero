# Write a Python program to get a number from the user and find the factorial of that number using a different method (without recursion).
# Enter a number: 5
# Factorial of 5 is: 120
num = int(input("Enter a number: "))
fact=1
for i in range(num,1,-1):
    fact*=i
print(f"Factorial of {num} is: {fact}")