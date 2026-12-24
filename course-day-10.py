#function with output
from unittest import result


def my_function():
    return 3*2

def format_name(first_name, last_name):
    formatted_f_name = first_name.title()
    formatted_l_name = last_name.title()
    return f"{formatted_f_name} {formatted_l_name}"
formatted_string = format_name("bhavesh", 'khullar')
print(formatted_string)

def function_1(text):
    return text + text

def function_2(text):
    return text.title()

output = function_2(function_1("hello"))
print(output)


def format_name(first_name, last_name):
    if first_name == "" or last_name == "":
        return "You didn't provide valid inputs."
    formatted_f_name = first_name.title()
    formatted_l_name = last_name.title()
    return f"{formatted_f_name} {formatted_l_name}"
print(format_name(input("What is your first name? "), input("What is your last name? ")))


#leap year
def is_leap_year(year):
    # A leap year is divisible by 4
    # Except if divisible by 100, unless also divisible by 400
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False

# Call your function with hard-coded values
print(is_leap_year(2400))  # Example Return: True
print(is_leap_year(1989))  # Example Return: False

#docstrings in python is used to describe the purpose of a function or a module. It is a string literal that appears right after the definition of a function, method, class, or module. Docstrings are used to provide documentation for the code and can be accessed using the help() function.
def format_name(first_name, last_name):
    #"""take a first and last name and fo
    # rmat it to return the title case version of the name.""""
    formatted_f_name = first_name.title()
    formatted_l_name = last_name.title()
    return f"{formatted_f_name} {formatted_l_name}"
formatted_string = format_name("bhavesh", 'khullar')

#calculator project
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
def calculator():
    should_accumulate = True
    num1 = float(input("What is the first number?: "))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What is the next number?: "))
        answer = operations[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")

        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()


calculator()