# Write a Python program to get 10 float values from the user and convert them to integers.
n=[]
for i in range(10):
    curr_value=float(input(f"Enter {i+1} value: "))
    n.append(int(curr_value))
print(n)