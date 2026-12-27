marks=[]
for i in range(10):
    curr_marks=int(input("Enter your marks: "))
    marks.append(curr_marks)
print(marks)
sum=0
product=0
for i in marks:
    sum=sum+1
    product=product*i
total=sum+product
print(f"Final result (sum + product): {total}")