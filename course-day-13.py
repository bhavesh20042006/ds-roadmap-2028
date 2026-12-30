def my_function():
    for i in range(1, 20):
        if i == 20:
            print("You got it")




my_function()

# Describe the Problem - Write your answers as comments:
# 1. What is the for loop doing?
# 2. When is the function meant to print "You got it"?
# 3. What are your assumptions about the value of i?
# 1. The for loop is iterating through the numbers 1 to 20 (inclusive) and checking each number.
# 2. The function is meant to print "You got it" when the value of i is equal to 20.


def my_function():
    for i in range(1, 21):
        if i == 20:
            print("You got it")
my_function()



from random import randint
dice_images = ["❶", "❷", "❸", "❹", "❺", "❻"]
dice_num = randint(0, 5)
print(dice_images[dice_num])



year = int(input("What's your year of birth?"))

if year >= 1980 and year <= 1994:
    print("You are a millennial.")
elif year > 1994:
    print("You are a Gen Z.")


try:
    age = int(input("How old are you?"))
except ValueError:
    print("you have typed in a invalid number . please try again with a numerical value like 15.")
    age = int(input("How old are you?"))
if age >= 18:
    print(f"You can drive at age {age}.")


pages = int(input("Number of pages: "))
word_per_page = int(input("Number of words per page: "))
total_words = pages * word_per_page
print(total_words)



import random

def add(n1, n2):
    return n1 + n2

def mutate(a_list):
    b_list = []
    for item in a_list:
        new_item = item * 2
        new_item += random.randint(1, 3)
        new_item = add(new_item, item)
        b_list.append(new_item)
    print(b_list)

mutate([1, 2, 3, 5, 8, 13])


