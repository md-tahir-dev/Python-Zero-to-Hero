# Write a Python program to get 5 numbers from the user, store them in an array (list), and then find and display the minimum number.
l=[]
# print(type(l))
for i in range(5):
    curr_val=int(input(f"Enter a {i+1} element: "))
    l.append(curr_val)
# print(l)
smallest=l[0]
for i in range(1,5):
    if(l[i]<smallest):
        smallest=l[i]

print(f"Smallest element is {smallest}.")