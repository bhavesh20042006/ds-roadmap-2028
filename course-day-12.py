#scope in python is the region of the program where a namespace is directly accessible. In Python, there are four types of scopes:
enemies = 1


def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")


increase_enemies()
print(f"enemies outside function: {enemies}")




#local scope it exists within function
def game():
    def drink_potion():
        potion_strength = 2
        print(potion_strength)
    drink_potion()


#global scope you create/define ur variables
player_health = 10
def drink_potion():
    potion_strength = 2
    print(player_health)
drink_potion()
print(player_health)


#there is no block scope in python
game_level = 3
enemies = ["skeletons", "zombies","alien"]

if game_level < 5:
    new_enemy = enemies[0]
#new variables can be created inside variables and will not affect the outer scope
print(new_enemy)


def create_enemy():
    if game_level < 5:
        new_enemy = enemies[1]
#new variables can be created inside functions and cannot be accessed from outside unless called
    print(new_enemy)


def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

    # Modifying Global Scope

enemies = 1


def increase_enemies():
    global enemies
    #this shows that we can use outer variables inside a function by declaring the variable as the global variable.
    enemies += 1
    print(f"enemies inside function: {enemies}")


increase_enemies()
print(f"enemies outside function: {enemies}")


#or by

enemies = 1


def increase_enemies(enemy):
    print(f"enemies inside function: {enemy}")
    return enemy + 1


enemies = increase_enemies(enemies)
print(f"enemies outside function: {enemies}")


# global constants
pi = 3.14159
google_url = "https://www.google.com"






def my_func():
    print(google_url)




#number guessing game
import random


# Choosing a random number between 1 and 100
random_choice = random.randint(1, 100)

# Function to set difficulty
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

def game():
    if difficulty == "easy":
        number_of_turns = 10
    elif difficulty == "hard":
        number_of_turns = 5
    else:
        print("Invalid difficulty. Defaulting to easy.")
        number_of_turns = 10

    game_ends = False

    while not game_ends:
        print(f"You have {number_of_turns} attempts remaining to guess the number.")
        try:
            user_input = int(input("Make a guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_input > random_choice:
            print("Too high.\nGuess again.")
        elif user_input < random_choice:
            print("Too low.\nGuess again.")
        else:
            print(f"You got it! The answer was {random_choice}.")
            game_ends = True
            continue

        number_of_turns -= 1
        if number_of_turns == 0:
            print(f"You've run out of guesses. The number was {random_choice}. Game over.")
            game_ends = True

game()