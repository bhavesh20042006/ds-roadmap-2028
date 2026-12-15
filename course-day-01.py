print("hello world")
# print function is used to print the output to the console. In this case, it will print "hello world" when the code is executed.

#strings in python are sequences of characters enclosed in either single quotes (' ') or double quotes (" "). They can be used to represent text data.
print("This is a string in single quotes.")

#syntax error occurs when the code violates the rules of the programming language. For example, if you forget to close a string with a matching quote, it will result in a syntax error.
#print("This will cause a syntax error because the string is not closed properly)

print("hello world\nThis is a new line.\nThis is another new line.")
#\n is an escape character that represents a new line. When used in a string, it will create a line break in the output.

#string concatenation is the process of combining two or more strings together. In Python, you can concatenate strings using the + operator.
print("Hello" + " " + "World")
print("hello " + "world")

#indentation error occurs when the code is not properly indented according to Python's rules. Python uses indentation to define blocks of code, so it's important to maintain consistent indentation levels.
#    print("This line has an indentation error.")

#input function is used to take input from the user. It allows the program to pause and wait for the user to enter some data.
name = input("What is your name? ")
print("Hello, " + name + "!")
print("hello " + input("What is your name ? ") + "!")

#variable is a named storage that can hold data. In Python, you can create variables by assigning values to them using the = operator.
name = input("What is your name? ")     #here name is a variable that stores the user's input. The input function prompts the user to enter their name, and the entered value is assigned to the variable name.
print("Hello, " + name + "!")

name = "jack"  #here name is a variable that stores the string "jack". The value of the variable can be changed later in the code.
print("name")
name = "jill"  #here name is a variable that stores the string "jill". The value of the variable can be changed later in the code.
print("name")

#len function is used to get the length of a string or other iterable objects. It returns the number of characters in the string.
name = input("What is your name? ")
length = len(name)  
print("Your name has " + str(length) + " characters.")  

#rules for naming variables in Python:
# 1. Variable names can only contain letters, numbers, and underscores (_). They cannot
# 2. Variable names cannot start with a number. They must begin with a letter or an underscore.
# 3. Variable names are case-sensitive. For example, name and Name would be considered different variables.
# 4. Variable names cannot be the same as Python keywords (reserved words). For example
# 5. Variable names should be descriptive and meaningful, so that they convey the purpose of the variable.
# 6 . Variable names should not contain spaces. If you want to use multiple words in a variable name, you can use underscores (_) to separate them (e.g., first_name, last_name).

#band name generator 
print("Welcome to the Band Name Generator.")
city = input("What's the name of the city you grew up in? ")
pet = input("What's your pet's name? ")
band_name = city + " " + pet
print("Your band name could be " + band_name)