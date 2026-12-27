# Write a Python program to find the area of a triangle, then get a number from the user, find the square of that number, add it to the area of the triangle, and display the total result to the user.

# Enter base of triangle: 10
# Enter height of triangle: 5
# Area of triangle: 25.0
# Enter a number: 4
# Square of number: 16
# Total result (area + square): 41.0

base=float(input("Enter base of triangle: "))
height=float(input("Enter height of triangle: "))

area=float(base*height)/2
print(f"Area of triangle: {area}")
num=int(input(f"Enter a number: "))

square=num*num

total=area+square

print(f"Square of number: {square}")
print(f"Total result (area + square): {total}")