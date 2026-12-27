# . Write a recursive function to calculate the sum of first n natural numbers.
def sum (n):
    if(n==0 or n ==1):
        return 1
    return n + sum(n-1)
a = int(input("Enter a number: "))
sumofA=sum(a)
print(f"the sum of first n natural numbers is {sumofA}")