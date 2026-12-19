#loops in python helps in repeating a block of code multiple times until a certain condition is met. There are two main types of loops in Python: for loops and while loops.
#for loops are used to iterate over a sequence (like a list, tuple, dictionary, set, or string) and execute a block of code for each item in the sequence. The syntax for a for loop is as follows: 
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
    print(fruit + " pie")
    print(fruits)
print(fruits)

#highest scores
students_scores = [78, 90, 85, 92, 88, 95, 80, 89, 91, 87, 93, 84, 86, 94, 82, 81, 79, 83, 96, 97, 98]
total_exam_scores = sum(students_scores)

sum = 0
for score in students_scores:
    sum += score
print(sum)



max_score = max(students_scores)

max = 0
for score in students_scores:
    if score > max:
        max = score
    else:
        continue
print(max)

for number in range(1, 11):
    print(number)

for number in range(1, 11, 2):
    print(number)

total = 0
for number in range(1,101):
    total += number
print(total)

#fizzbuzz
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

#py password generator
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

password = ""
for char in range(1, nr_letters + 1):
    password += random.choice(letters)

for char in range(1, nr_symbols + 1):
    password += random.choice(symbols)

for char in range(1, nr_numbers + 1):
    password += random.choice(numbers)

print(password) 


letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
list = []
for char in range(1, nr_letters + 1):
    list.append(random.choice(letters))
for char in range(1, nr_symbols + 1):
    list.append(random.choice(symbols))
for char in range(1, nr_numbers + 1):
    list.append(random.choice(numbers))
random.shuffle(list)
password = ""
for char in list:
    password += char
    
print(password) 