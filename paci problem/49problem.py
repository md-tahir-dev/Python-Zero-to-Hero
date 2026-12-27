# Write a Python program to get 2 numbers from the user, find their cube, add both results, and display the final result to the user.
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))

cube_num1=num1*num1*num1
cube_num2=num2*num2*num2

print(f"Cube of first number: {cube_num1}")
print(f"Cube of second number: {cube_num2}")

sum_cube=cube_num1+cube_num2

print(f"Sum of cubes: {sum_cube}")