# Get 10 student names from the user and store them in a list.
# Display the list of student names in reverse order.
# Remove the first and last student names from the list.
# Display the updated list to the user.
name=[]
for i in range(10):
    curr_name=input(f"Enter student {i+1}: ")
    name.append(curr_name)

print(f"Original list: {name}")
reversed_list = name[::-1]
print(f"Reverse order: {reversed_list}")
name.pop(0)
name.pop(-1)
print(f"After removing first and last: {name}")
