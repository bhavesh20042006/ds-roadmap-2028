#conditional statements: these statements allow you to make decisions in your code based on certain conditions. The most common conditional statements are `if`, `elif`, and `else`.
'''if condition:
        do something
    elif another_condition:
       do something else
    else:
       do something different'''

water_level = 75
if water_level > 80:
    print("Water level is too high!")
elif water_level < 20:
    print("Water level is too low!")
else:
    print("Water level is just right.")

#comparison operators: these operators allow you to compare values and return a boolean value (True or False). The most common comparison operators are `==`, `!=`, `>`, `<`, `>=`, and `<=`.
#1 == (equal to)
#2 != (not equal to)
#3 > (greater than)
#4 < (less than)
#5 >= (greater than or equal to)
#6 <= (less than or equal to)

#modulo operator: this operator returns the remainder of a division operation. It is represented by the `%` symbol. For example, `5 % 2` would return `1`, because 5 divided by 2 is 2 with a remainder of 1.
print(5 % 2) # returns 1

number = int(input("Enter a number: "))
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

#python pizza deleviries
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L ")
add_pepperoni = input("Do you want pepperoni? Y or N ")
extra_cheese = input("Do you want extra cheese? Y or N ")
if size == "S":
    bill = 15
    if add_pepperoni == "Y":
        bill += 2
elif size == "M":
    bill = 20
    if add_pepperoni == "Y":
        bill += 3
else:
    bill = 25
    if add_pepperoni == "Y":
        bill += 3
if extra_cheese == "Y":
    bill += 1
print(f"Your final bill is ${bill}.")

#logical operators: these operators allow you to combine multiple conditions and return a boolean value (True or False). The most common logical operators are `and`, `or`, and `not`.
# and: returns True if both conditions are True
# or: returns True if at least one condition is True
# not: returns True if the condition is False, and vice versa

print("welcome to the rollercoaster!" )
height = int(input("What is your height in cm? "))
if height >= 120:
    print("You can ride the rollercoaster!")
    sum = 0
    age = int(input("What is your age? "))
    if age < 12:
        print("child ticket is $5.")
        sum += 5
    elif age <= 18:
        print("youth ticket is $7.")
        sum += 7
    elif age >= 45 and age <= 55:
        print("Everything is going to be ok. Have a free ride on us!")
    else:
        print("adult ticket is $12.")
        sum += 12
    want_photo = input("Do you want a photo taken? Y or N. ")
    if want_photo == "Y":
        sum += 3
    print(f"Your total bill is ${sum}.")
else:
    print("Sorry, you are not tall enough to ride the rollercoaster.")

#treasure island game
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('You\'re at a cross road. Where do you want to go? Type "left" or "right" ').lower()
if choice1 == "left":
    choice2 = input('You\'ve come to a lake. There is an island in the middle of the lake. Type "wait" to wait for a boat. Type "swim" to swim across. ').lower()
    if choice2 == "wait":
        choice3 = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. Which colour do you choose? ").lower()
        if choice3 == "red":
            print("It's a room full of fire. Game Over.")
        elif choice3 == "yellow":
            print("You found the treasure! You Win!")
        elif choice3 == "blue":
            print("You enter a room of beasts. Game Over.")
        else:
            print("You chose a door that doesn't exist. Game Over.")
    else:
        print("You get attacked by an angry trout. Game Over.")
else:
    print("You fell into a hole. Game Over.")