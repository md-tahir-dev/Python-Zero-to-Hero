# Write a Python program to find the minimum number from a list using a function.
def min_num(num):
    min_val=num[0]
    for i in range(1,len(num)):
        if(num[i]<min_val):
            min_val=num[i]
    return min_val
num=[2,3,1,4,7] 
print(f"Minimin value is {min_num(num)}")