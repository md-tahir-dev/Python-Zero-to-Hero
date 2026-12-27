# Write a Python program to get 5 color names from the user in a list, display that list, remove the first color, and then display all the remaining colors to the user.
color=[]
for i in range(5):
    curr_color=input(f"Enter color {i+1}: ")
    color.append(curr_color)
print(f"Original list of colors: {color}")
color.pop(0)
print(f"List after removing the first color: {color}")
