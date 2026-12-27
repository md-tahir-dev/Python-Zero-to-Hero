English=int(input("Enter your English marks: "))
Mathematics=int(input("Enter your Mathematics marks: "))
Physics=int(input("Enter your Physics marks: "))
Chemistry=int(input("Enter your Chemistry marks: "))
Biology=int(input("Enter your Biology marks: "))
Computer=int(input("Enter your Computer Science marks: "))
total_marks=600
total_student=English+Mathematics+Physics+Chemistry+Biology+Computer
percentage=(total_student/total_marks)*100
average=total_student/6
print(f"Your total marks is {total_student}")
print(f"Your percentage is {percentage:.2f}")
print(f"Your average is {average:.2f}")
