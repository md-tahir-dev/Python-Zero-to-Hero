# Write a Python program to find the area and perimeter of a square using a function. Then, find the square root of its area and the square root of its perimeter, add both results together, and display the final result to the user.
import math
def calArea(l):
    area=l*l
    Perimeter = 4*l
    square_area=math.sqrt(area)
    square_perimeter=math.sqrt(Perimeter)
    result = square_area+square_perimeter
    print(f"Final Result: {result}")
l = 16
calArea(l)