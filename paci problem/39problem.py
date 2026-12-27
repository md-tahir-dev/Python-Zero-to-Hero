# Get 5 color names from the user and store them in a list.

# Display the original list.

# Remove the first color from the list.

# Display the updated list of colors to the user.
color =[]
for i in range(5):
    curr_color=input(f"Enter color for Element {i+1}: ")
    color.append(curr_color)
print(f"Original list of colors: {color}")
color.pop(0)
print(f"List after removing the first color: {color}")