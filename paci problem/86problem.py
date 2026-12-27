# Write a Python program to generate numbers from 0 to 20 that are divisible by 3, generate numbers from 0 to 20 that are divisible by 5, and then add both generated numbers to display the total result.
sum_3=0
sum_5=0
for i in range(21):
    if(i%3==0):
        sum_3+=i
    if(i%5==0):
        sum_5+=i
print(f"Sum of numbers divisible by 3: {sum_3}")
print(f"Sum of numbers divisible by 5: {sum_5}")
print(f"Total Result: {sum_5+sum_3}")