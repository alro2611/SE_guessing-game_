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

#task 2: 
#implementing 2 hints

#task 2: implementing 2 hints

word = "drive"
attempts -= 1
print("Attempts left:", attempts)

#first hint
word = "drive"
guess = input("Please enter a 5-letter word: ")

if len(guess) == 5:
    guess = guess.lower()


#second hint

#fiding the position

    letters = []
    positions = []

#comparing the position
    for i in range(5):
        if guess[i] in word:
            letters.append(guess[i])

#display the the numbers of the positions
        if guess[i] == word[i]:
            positions.append(str(i + 1))

#no matching letters/no correct positions

    if not letters:
        letters = ["none"]

    if not positions:
        positions = ["none"]

print("Letters in the word:", " ".join(letters))
print("Correct positions:", " ".join(positions))

#task 3
# 3 new words
words = ["drive", "class", "brain"]
used_words = []

#option 1: exit the game
while len(used_words) < 3:
    word = input("Please enter a 5-letter word, or type 'exit': ")

    if word == "exit":
        print("Game ended.")
        break

    if len(word) != 5:
        print("Please enter a 5-letter word.")
        continue

    if word in used_words:
        print("Hey! You already used that word. Try a different one.")
        continue

    used_words.append(word)

    print("Starting game with word:", word)
    
    #asking the user if they want to play again
    play = input("Do you want to play again? yes/no: ")

    if play == "exit" or play == "no":
        print("Thanks for playing!")
        break
    elif play == "yes":
        print("Yay! New round!")
    else:
        print("Okay, thanks for playing!")
        break
else:
    print("You played 3 games with different words!")