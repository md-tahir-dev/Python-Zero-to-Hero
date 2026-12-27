# Write a python function to remove a given word from a list and strip it at the same time.
def removeWord(fruit,Word):
    Word = Word.strip()
    if Word in fruit:
        fruit.remove(Word)
    return fruit

fruits=["Apple","Mango","Banana","Grapes","Orange"]
Word="Apple"

return_list = removeWord(fruits,Word)
print(return_list)