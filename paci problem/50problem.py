# Write a Python program to get 2 numbers from the user, store them in variables, and interchange their values without using a temporary variable.

num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))

print(f"Before swapping: num1 = {num1}, num2 = {num2}")

num1,num2=num2,num1

print(f"After swapping: num1 = {num1}, num2 = {num2}")