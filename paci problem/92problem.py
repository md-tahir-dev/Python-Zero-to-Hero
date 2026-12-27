# Take a number from the user and display its multiplication table in reverse order, multiplying only by odd numbers.
n = int (input("Enter a number: "))
for i in range(9,0,-2):
    print(f"{n} X {i} = {n*i}")
