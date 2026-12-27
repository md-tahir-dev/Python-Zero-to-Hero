# Write a program to find out whether a student has passed or failed if it requires a total of 40% and at least 33% in each subject to pass. Assume 3 subjects and take marks as an input from the user.
english = int(input("Enter your number in english out of 100: "))
computer = int(input("Enter your number in computer out of 100: "))
math = int(input("Enter your number in math out of 100: "))
total_marks=300
student_marks=english+computer+math
percentage=(student_marks/total_marks)*100
if english<33 or computer<33 or math<33:
    print("Fail due to you got marks below then 40% in subjects")
elif percentage<40:
    print("Fail due you got marks below then 33% in overall subjects")
else:
    print("Passed")