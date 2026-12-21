#hangman
import random
lifes = 6
word_list = ["apple", "banana", "cherry", "date", "elderberry"]
chosen_word = random.choice(word_list)
print(chosen_word)  # This line is for testing purposes; remove it in production
placeholder = "_" * len(chosen_word)
game_over = False
correct_letters = []
while not game_over:
    guess = input("Guess the letter: ").lower()
         
    display = ""
    for letter in chosen_word:
        if guess == letter:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
     
    print(display)
if guess not in chosen_word:
        lifes -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        print(f"You have {lifes} lives left.")
        if lifes == 0:
            game_over = True
            print("You lose!")
if "_" not in display:
     game_over = True
     print("You win!")