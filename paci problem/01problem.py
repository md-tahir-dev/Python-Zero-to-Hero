# number              square              cube
# 1                   1                   1
# 2                   4                   8
# 3                   9                   27
# 4                   16                  64
# 5                   25                  125
# 6                   36                  216
print("number              square              Cube")
for i in range(1,6):
    print(f"{i}                   {i*i}              {i*i*i}")