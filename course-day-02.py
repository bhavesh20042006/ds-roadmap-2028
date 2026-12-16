#subscripting: In Python, you can access individual characters in a string using indexing. The index starts at 0 for the first character, 1 for the second character, and so on. You can also use negative indexing to access characters from the end of the string, where -1 refers to the last character, -2 to the second last character, and so on. For example:
print("hello"[0])
print("hello"[-1])

#data types 
#1 strings: Strings are sequences of characters enclosed in either single quotes (" ") or double quotes (" "). They are used to represent text data. For example:
name = "John Doe"
print("123" + "456")  #concatenation
#2 integers: Integers are whole numbers without decimal points. They can be positive or negative. For example:
age = 25
print(10 + 5)  
#3 floats: Floats are numbers that have decimal points. They can also be positive or negative. For example:
height = 5.9
#4 booleans: Booleans are a data type that can have one of two values: True or False. They are often used for conditional statements and logical operations. For example:
is_student = True

#type checking: In Python, you can check the data type of a variable using the type() function. For example:
print(type(name))  # Output: <class 'str'>
print(type(age))   # Output: <class 'int'>  
print(type(height))  # Output: <class 'float'>
print(type(is_student))  # Output: <class 'bool'>

#type conversion: In Python, you can convert between different data types using built-in functions. For example:
# Convert integer to string
age_str = str(age)
# Convert string to integer
age_int = int(age_str)
print(type(age_int))  # Output: <class 'int'>

name_of_the_user = input("What is your name? ")
length_of_the_user_name = len(name_of_the_user)
print("Your name has " + str(length_of_the_user_name) + " characters.")

#math operations: Python supports various mathematical operations such as addition (+), subtraction (-), multiplication (*), division (/), and modulus (%). For example:
num1 = 10
num2 = 3
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
modulus = num1 % num2
power = num1 ** num2  
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Modulus:", modulus)
print("Power:", power)

#pemdas rule: In Python, the order of operations follows the PEMDAS rule, which stands for Parentheses, Exponents, Multiplication and Division (from left to right), and Addition and Subtraction (from left to right). For example:
#()
#**
#* or /
#+ or -

print(3 * 3 + 3 / 3 - 3)

#bmi calculator
height = 1.65
weight = 68
bmi = weight / (height ** 2)
print("Your BMI is: " + str(bmi))

#rounding numbers: In Python, you can round numbers to a specified number of decimal places using the round() function. For example:
print(round(3.14159, 2))  
print(round(3.14159))     

#assignment operators: In Python, assignment operators are used to assign values to variables. The most common assignment operator is the equal sign (=), which assigns the value on the right to the variable on the left. For example:
score = 10
#score = score + 5
score += 5  
score -= 3
score *= 2
score /= 4
print("Final score:", score)

#f-strings: In Python, f-strings (formatted string literals) allow you to embed expressions inside string literals using curly braces {}. They provide a convenient way to format strings with variables and expressions. For example:
name = "Alice"
age = 30
is_student = True
print(f"My name is {name} and I am {age} years old. Am I a student? {is_student}.")

#tip calculator
print("Welcome to the tip calculator.")
total_bill = float(input("What was the total bill? $"))
tip_percentage = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
per_person = int(input("How many people to split the bill? "))
tip_amount = total_bill * (tip_percentage / 100)
total_amount = total_bill + tip_amount
amount_per_person = total_amount / per_person
final_amount_per_person = round(amount_per_person, 2)
print(f"Each person should pay: ${final_amount_per_person}")

