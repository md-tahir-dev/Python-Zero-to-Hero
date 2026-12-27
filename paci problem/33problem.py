# Write a Python program to get two numbers from the user, pass them to a function, and find the minimum of the two numbers.
def find_min(num1,num2):
    if(num1<num2):
        print(f"{num1} is minimum.")
    else:
        print(f"{num2} is minimum.")
num1 = int(input("Enter first element: "))
num2 = int(input("Enter second element: "))
find_min(num1,num2)