a = {1,2,3,3,2,4,24,46,45,3,5,2,"tahir"}
print(a,type(a))
a.add(555)
print(a)
a.update([7, 8, 9])
print(a)
a.remove(46)
print(a)
a.discard(56)
print(a)
c = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(c.union(b))
print(c.intersection(b))
print(c.difference(b))
print(c.symmetric_difference(b))


x = {1, 2}
y = {1, 2, 3, 4}

print(x.issubset(y))