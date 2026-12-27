# Write a Python program to get 5 subject marks, store them in an array, and also get the student’s name. Find the total and average marks, and display each subject’s marks.
marks=[]
sum=0
total_marks=500

name=input("Enter student name: ")

English_Marks=int(input("Enter marks for English: "))
AI_Marks=int(input("Enter marks for AI: "))
Physics_Marks=int(input("Enter marks for Physics: "))
Math_Marks=int(input("Enter marks for Math: "))
Computer_Marks=int(input("Enter marks for Computer: "))

marks.append(English_Marks)
marks.append(AI_Marks)
marks.append(Physics_Marks)
marks.append(Math_Marks)
marks.append(Computer_Marks)

print(f"Hi {name}, welcome to your class report.")

for i in marks:
    sum+=i

print(f"Your total marks are: {sum}")
print("See your subject marks:")

print(f"English: {English_Marks}")
print(f"AI: {AI_Marks}")
print(f"Physics: {Physics_Marks}")
print(f"Math: {Math_Marks}")
print(f"Computer: {Computer_Marks}")

avg=float(sum/total_marks)*100

print(f"Your marks average is = {avg}")