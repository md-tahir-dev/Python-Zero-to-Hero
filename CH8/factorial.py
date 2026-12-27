# fact(5)=5*4*3*2*1=120
def fact(n):
    if(n==1 or n==0):
        return 1
    return n * fact(n - 1)


a = int(input("Enter a number: "))
factorial = fact(a)

print(f"The factorial of {a} is {factorial}")
