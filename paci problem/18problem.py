num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))

a=num1
b=num1
c=num1
d=num1
e=num1
f=num1

a+=num2
b-=num2
c*=num2
d/=num2
e%=num2
f**=num2

total = a + b + c + d + e + f
print(f"Results are: {a}, {b}, {c}, {d}, {e}, {f}")
print(f"The sum of all results is {total}")