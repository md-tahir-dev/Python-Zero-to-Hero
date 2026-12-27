num=[]
square_num=[]
cube_num=[]
for i in range(6):
    curr_element1=int(input(f"Enter number {i+1}: "))
    num.append(curr_element1)
print(f"Original list: {num}")
for i in range(3):
    curr_element2=num[i]*num[i]
    square_num.append(curr_element2)
print(f"Squares of first three numbers: {square_num}")
for i in range(3,6):
    curr_element3=num[i]*num[i]*num[i]
    cube_num.append(curr_element3)
print(f"Cubes of next three numbers: {cube_num}")