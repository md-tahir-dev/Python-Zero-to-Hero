# Write a Python program to check whether the user’s input is:
# An alphabet character (and then determine if it is a vowel or consonant), or
# A number (in which case display “It is number”).
def check():
    val=input("Enter an element: ")
    if(val.isalpha()):
        if(val=='a'or val=='A'or val == 'e' or val =='E' or val=='i' or val=='I'or val=='o'or val == 'O' or val =='u' or val=='U' ):
            print("it is a vowel")
            return
        else:
            print("it is a consonant")
    if val.isnumeric():
        print("It is number")

check()