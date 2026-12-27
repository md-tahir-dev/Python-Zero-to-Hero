a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
c=int(input("Enter number 3: "))
if(a>b and a>c):
    print(f"The maximum number is {a}")
elif(b>a and b>c):
    print(f"The maximum number is {b}")
else:
    print(f"The maximum number is {c}")

