# Write a Python program to check whether a number entered by the user is even or odd, and then find and display the square of that number.
n=int(input("Enter a number: "))
if(n%2==0):
    print(f"Your entered number is even.")
else:
    print(f"Your entered number is odd.")
print(f"Square of {n} is: {n*n}")