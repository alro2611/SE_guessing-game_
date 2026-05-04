#task 1: to implement the game without any hints

#display a welcome message to the user 
welcome = input("Welcome to the game! Guess a 5-letter word.")

#count the amount of attempts
attempts = 6

#define a 5-letter word
word = "drive"

#player has 6 attempts to guess the word
while attempts > 0:
    guess = input("Please enter a word: ")

#the user has to enter only 5 characters

    if len(guess) != 5:
        print("Please enter exactly 5 characters.")
        continue
    if guess == word:
        print("You won!")
        break

    attempts -= 1
    print("Attempts left:", attempts)

else:
    print("You lost! The word was:", word)


word = "drive"
attempts = 6