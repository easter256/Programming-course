#I imported random words from a library[but it is more harder to guess]

# Get a random word from a Library
from random_word import RandomWords

word = RandomWords()

print()
print("Welcome to the word guessing game! ")
print()
#Set the variables

secret = word.get_random_word()

letters = len(secret)

guess_count = 0

guess = ""

#Print the number of letters the word has
print(f"The word has {letters} letters.")
print()

#Create a while loop
while guess != secret:
        #Get input from the user as guess and set it to lowercase
        guess = input("What is your guess? ").lower()
        
        if len(guess) != letters:
            print("Sorry, the guess must have the same number of letters as the secret word.")
        else:
        
            if guess != secret:
                #Display the letters in the word as "_" and dispaly hints in capital letters
                display = [letter if letter in guess else "_" for letter in secret]
                print("Your hint is: ", end="")
                print(" ".join(display).upper())
                print()
            else:
                print()
        #Count number of guesses
        guess_count += 1

    #Verify if correct then end the game else continue 
        if guess == secret:
            print("Congratulations! You guessed it!")
            
            #Display the total number of guesses
            if guess_count == 1:
                print("It took you 1 guess.")
            else:
                print(f"It took you {guess_count} guesses.")

print()