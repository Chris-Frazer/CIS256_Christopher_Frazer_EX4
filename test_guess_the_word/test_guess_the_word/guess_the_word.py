# Christopher Frazer
# EX 4
# November 2 2025

# This program will run a game that will have the user guess a word. The program will determine the word from a predefined list, then have the user guess the word one letter at a time. 
# The program will inform the user if each of their guesses is correct or incorrect until they completely guess the word. There will be a set number of attempts the user has. 

# This library will allow the program to randomly select the word for us
import random
import string

# This will be the random list of words 
word_list = ["Anchovies", "Artichoke", "Bacon", "Basil", "Chicken", "Feta", "Garlic", "Ham", "Jalapenos", "Mozzarella", "Mushrooms", "Olives", "Onion", "Parmesan", 
             "Peppers", "Pepperoni", "Pineapple", "Ricotta", "Sausage", "Spinach", "Tomato"]



# This variable will help the user determine if they want to play more than one wrong. It'll loop them through at least one iteration of the game. 
user_continues = True

# This greeting will welcome the user and introduce the game
print("Hello! Welcome to the word guessing game! \nYou will guess a word (one letter at a time), and I will let you know if your guess is right or wrong.")
print("You can guess incorrectly up to 15 times. If you do not guess the word in your allotted amount of attempts, you will lose the round!")
print("Hint: The word will be a common pizza topping!")



while user_continues == True:
    # This random integer uses the random library to randomly generate a number that will coordinate with a value from the word_list
    random_index = random.randint(0, (len(word_list) -1))

    # These variables will determine the random word based off of the above index, changes it to lower case, and determine the amount of letters the user will have to guess 
    random_word = word_list[random_index].lower()
    word_length = len(random_word)
    
    # This variable tracks how many letters the user has guessed correctly 
    correct_letters = 0

    # This variable will help track how many guesses the user has had per letter
    letter_attempt = 0

    # This variable will track what the correct letter should be
    current_letter = ""

    # Keeps track of the total guesses per word
    total_guesses = 0

    # Creates an empty string variable where the user's correct guesses will be stored to build the correct word.
    # This will determine if the user guessed correctly in the end, or if they just exhausted their 15 attempts
    guessed_word = ""

    # Loops through the length of word until user has guessed all the correct letters or ran out of guess attempts
    while (correct_letters < word_length) and (letter_attempt < 15):
        
        # Sets the current_letter variable so the program knows what the user's input should be
        current_letter = random_word[correct_letters]

        # Allows the user to guess, and sets their input to lowercase to prevent case-sensitive answers
        user_guess = input("Guess: ").lower()

        # Moves forward appropriately depending on if the user guess correctly or incorrectly
        if user_guess == current_letter:
            print("Correct!")
            
            # Tracks the new guess
            total_guesses += 1
            #Starts building the guessed word to later determine if the user guessed correctly
            guessed_word += user_guess
            print(guessed_word) # temp *************
            # Tells the program the user has guessed one letter correctly
            correct_letters += 1

            #Sets up the next letter if the word still has more letters to guess
            if correct_letters < word_length:
                # Sets the current_letter variable to the next letter
                current_letter = random_word[correct_letters]
            else:
                break

        # Proceeds if the user guessed incorrectly 
        else:
            print("Incorrect, please try again!")
            # Tracks the amount of guesses per letter
            letter_attempt += 1
            # Tracks the new guess
            total_guesses += 1

    # Determines if the user won or lost
    if guessed_word == random_word:
        print(f"You guessed the full word {random_word} correctly! It took you {total_guesses} total guesses to find the right word.")
    else:
        print(f"Sorry, you did not guess the full word in the allotted amount of attempts! The correct word is: {random_word}.")

    # Asks the user if they would like to continue 
    play_again = input("Would you like to play again? Please enter 'Y' to continue: ").lower()

    # Informs the user if they successfully choose to continue
    if play_again == "y":
        print("You chose to play again!")

    # Allows the user to exit the loop
    else:
        user_continues = False

# Exit message
print ("Thank you for playing!")



    