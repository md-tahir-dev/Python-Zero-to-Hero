# . Write a program using functions to find greatest of three numbers
def greatest(a,b,c):
    if(a>b and a>c):
        print(f"A is greater with the value {a}")
    elif(b>a and b>c):
        print(f"B is greater with the value {b}")
    elif(c>a and c>b):
        print(f"C is greater with the value {c}")
    


a =int(input("Enter first number: "))
b =int(input("Enter second number: "))
c =int(input("Enter third number: "))
greatest(a,b,c)