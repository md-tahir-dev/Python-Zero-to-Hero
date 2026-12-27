# Write a Python program to get 5 years from the user, store them in an array (list), and then display only the leap years back to the user.
year=[]
for i in range(5):
    curr_year=int(input("Enter a year: "))
    year.append(curr_year)
for y in year:
    if(y%4==0 and y%100!=0) or (y%400==0):
        print(f"{y} is leap year.")
