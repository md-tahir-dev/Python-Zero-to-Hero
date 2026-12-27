# Write a Python program to get 5 author names with their book names and display the last author with their book name.
book={}
for i in range(5):
    curr_author=input(f"Enter author {i+1} name: ")
    curr_book=input(f"Enter book name of {curr_author}: ")
    book[curr_author] = curr_book
last_index=len(book)-1
last_author=list(book.keys())[last_index]
last_book=list(book.values())[last_index]
print(f"Last author is: {last_author}")
print(f"Book name is: {last_book}")