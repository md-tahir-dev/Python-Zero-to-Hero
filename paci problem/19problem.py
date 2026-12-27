# A
# BC
# DEF
# GHIJ
# KLMNP
# QRSTUV

n=6
alpha=65
i=1
while(i<=n):
    for j in range(i):
        print(chr(alpha),end="")
        alpha+=1
    print()
    i+=1