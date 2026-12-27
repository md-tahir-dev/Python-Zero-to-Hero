# We need to write a Python program that displays only prime numbers from a given number (or list of numbers).
import math
def checkPRIME(l):
    app_l=[]
    for i in l:
        num=i
        square=int(math.sqrt(num))+1
        if num < 2:
            continue

        is_prime=True
        for j in range(2,square):
            if(num%j==0):
                is_prime=False
                break
        if is_prime:
            app_l.append(num)
        # is_prime=True
    print(app_l)
l=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
checkPRIME(l)