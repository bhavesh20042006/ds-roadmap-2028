#randomization : in python we can use random module to generate random numbers and perform randomization tasks. The random module provides various functions to generate random numbers, shuffle sequences, and select random elements from a list.
#module: a module is a file containing python code that can be imported and used in other python files. The random module is a built-in module in python that provides functions for generating random numbers and performing randomization tasks.

#import course-day-04(my_module)
#print(course-day-04(my_module).my_favourite_number)


import random

# generate a random integer between 1 and 10 (inclusive)
random_number = random.randint(1, 10)
print(random_number)

# generate a random float between 0 and 1
random_float = random.random()
print(random_float)

#generate a random float between 1 and 10
random_float_range = random.uniform(1, 10)
print(random_float_range)

#heads or tails
coin_flip = random.choice(["heads", "tails"])
print(coin_flip)
choice = random.randint(0, 1)
if choice == 0:
    print("heads")
else:
    print("tails")

#lists in python are ordered collections of items that can be of any data type. Lists are mutable, meaning that their contents can be changed after they are created. The random module provides functions to shuffle lists and select random elements from them.
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
states_of_america = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia","Wisconsin","Wyoming"]
print(states_of_america[0]) # prints the first state in the list
print(states_of_america[-1]) # prints the last state in the list
states_of_america[1] = "Alaska"
print(states_of_america[1]) 
states_of_america.append("Washington D.C.") # adds a new state to the end of the list

states_of_america.remove("Delaware") # removes a state from the list

states_of_america.sort() # sorts the list in alphabetical order

states_of_america.reverse() # reverses the order of the list

states_of_america.insert(1, "Delaware") # inserts a state at a specific index in the list

states_of_america.pop() # removes the last state from the list

states_of_america.extend(["Puerto Rico", "Guam", "American Samoa"]) # adds multiple states to the end of the list


#who will pay the bill?
names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(random.choice(names) + " will pay the bill!")
random_index = random.randint(0,4)
print(names[random_index] + " will pay the bill!")


fruits = ["apple", "banana", "cherry", "date", "elderberry"]
vegetables = ["asparagus", "broccoli", "carrot", "daikon", "eggplant"]
dirty_dozen = [fruits, vegetables]
print(dirty_dozen)

#rock , paper, scissors
choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)
your_choice = int(input("Enter 0 for rock, 1 for paper, or 2 for scissors: "))
if your_choice == 0:
    print("You chose rock.")
    if computer_choice == "scissors":
        print("Computer chose scissors. You win!")
    elif computer_choice == "paper":
        print("Computer chose paper. You lose!")
    else:
        print("Computer chose rock. It's a tie!")
elif your_choice == 1:
    print("You chose paper.")
    if computer_choice == "rock":
        print("Computer chose rock. You win!")
    elif computer_choice == "scissors":
        print("Computer chose scissors. You lose!")
    else:
        print("Computer chose paper. It's a tie!")
elif your_choice == 2:
    print("You chose scissors.")
    if computer_choice == "paper":
        print("Computer chose paper. You win!")
    elif computer_choice == "rock":
        print("Computer chose rock. You lose!")
    else:
        print("Computer chose scissors. It's a tie!")
else:
    print("Invalid choice. Please enter 0, 1, or 2.")