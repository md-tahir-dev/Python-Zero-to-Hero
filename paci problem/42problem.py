# Get 5 numbers from the user and store them in a tuple.
# Pass that tuple into a function.
# Inside the function, calculate both the sum and the product of those numbers.
# Display the total result back to the user.
def calculate(num):
    sum=0
    product=1
    for i in num:
        sum+=i
        product*=i
    print(f"Tuple: {num}")
    print(f"Sum of numbers: {sum}")
    print(f"Product of numbers: {product}")
    total=sum+product
    print(f"Total result: {total}")
num=()
# print(type(num))
for i in range(5):
    curr_num=int(input(f"Enter number {i+1}: "))
    # number = float(curr_num)
    num  += (curr_num,)
calculate(num)
