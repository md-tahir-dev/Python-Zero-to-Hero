n=int(input("Enter the number of row: "))
for i in range(n):
    print(" "* (n - i - 1),end="")
    print("*"*(i+1))
# O(n)