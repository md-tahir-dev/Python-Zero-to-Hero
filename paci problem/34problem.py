# Write a Python program to get an element from the user, store it in a list, and then count how many times that element appears in the list. Finally, display the result to the user.
n = int (input("How many elements do you want to enter? "))
l=[]
for i in range(n):
    curr_element=input(f"Enter element {i+1}: ")
    l.append(curr_element)
find=input("Enter the element you want to count: ")
count = l.count(find)
print(f"The element '{find}' appears {count} time(s) in the list.")