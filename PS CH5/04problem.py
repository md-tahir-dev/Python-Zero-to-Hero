#  What will be the length of following set s:
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?

# the length of this set will be 2
s = set()
s.add(20)
s.add(20.0) #because 20.0 and 20 is equal in python set ignore duplicate value 
s.add('20')
print(len(s))
print(s)