# Collect 10 student names from the user.
# Display the original list.
# Show the names in reverse order.
# Remove the first and last student names.
# Display the updated list.
student_name=[]
for i in range(10):
    curr_name=input(f"Enter {i+1} student name: ")
    student_name.append(curr_name)
print(f"Original list: {student_name}")
student_name.reverse()
print(f"Reverse order: {student_name}")
student_name.pop(0)
student_name.pop(-1)
print(f"After removing first and last: {student_name}")