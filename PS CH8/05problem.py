#  Write a python function to print first n lines of the following pattern.
# ***
# **
# *
# n = 3 
def pattern(n):
    for i in range(n):
        # print("\n")
        for j in range(n-i):
            print("*",end="")
        print()
n=3
pattern(n)