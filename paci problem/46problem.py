# Write a Python program to get a large number as the starting point and a lower number as the ending point. Display all numbers from large to lower and find their sum.
large=int(input("Enter large number: "))
low=int(input("Enter lower number: "))
sum=0
print("Numbers from large to lower: ",end="")
for i in range(large,low-1,-1):
    sum+=i
    print(f"{i}\t",end="")
print(f"\nSum of numbers: {sum}")