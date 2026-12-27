# Write a Python program to get two numbers and an operator from the user, perform the arithmetic operation, and restrict the user if the operator is not arithmetic. Use a function.
def calculator():
    num1=int(input("Enter a number 1: "))
    num2=int(input("Enter a number 2: "))
    op=input("Enter an operator: ")
    if(op=='+' or op =='-' or op == '*' or op == '/' or op == '%'):
        if(op=='+'):
            print(f"Sum is {num1+num2}")
        elif(op=='-'):
            print(f"Subtraction is {num1-num2}")
        elif(op=='*'):
            print(f"Multiplication is {num1*num2}")
        elif(op=='/'):
            print(f"divide is {num1/num2}")
        elif(op=='%'):
            print(f"mod is {num1%num2}")
        
    else:
        print("Enter operator from (+, -, *, /, and %)")

calculator()