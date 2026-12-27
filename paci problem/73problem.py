student={}

n = int (input("How much student's  data you want to enter: "))

for i in range(n):
    curr_student=input("Enter student name: ")
    curr_marks=float(input("Enter student marks: "))
    student[curr_student]=curr_marks

sorted_students = sorted(student.items(), key=lambda item: item[1], reverse=True)

second_largest_key, second_largest_value=sorted_students[1]

print(f"Student who got second highest marks{second_largest_key}, and marks {second_largest_value}.\n")