# Write a program to find whether a given number is prime or not.
n = int(input("Enter number: "))
i = 2
is_prime = True  
while i <= n**0.5:
    if n % i == 0:
        is_prime = False
        break
    i += 1

if n > 1 and is_prime:
    print("prime")
else:
    print("not prime")
