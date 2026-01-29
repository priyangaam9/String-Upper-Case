#Write a program to create a class IOString which consists of a constructor 
# that gives a default value to variable str1. 
# Next up create a method that gets a string as input from the user. 
# Create another method that will print the string in the upper case. 
# Next up create an object and call methods to get everything implemented.

class IOString:
    def __init__(self, user_input):
        self.user_input = user_input
        
    def display(self):
        print(self.user_input.upper())

a = input("Enter a word: ")
ob = IOString(a)
ob.display()



        