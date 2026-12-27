# Enter a sentence: Hello world
# "dlrow olleH."
# Write a Python program to get a sentence from the user, reverse that sentence, enclose it in double quotations, and put a full stop at the end of the sentence.
word="Hello World"
reversed_str=""
len_str=len(word)
for i in range(len_str,0,-1):
    reversed_str=word(i)+reversed_str

print(reversed_str)