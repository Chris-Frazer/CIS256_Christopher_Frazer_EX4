# Christopher Frazer
# EX 4
# November 2 2025

# This program will test the "guess_the_word" program by testing for the following:
# 1) Whether the word selected comes from the predefined list
# 2) Whether the guesses are processed correctly as either correct or incorrect

import guess_the_word

# This function will test whether the randomly selected word actually orignated from the predefined list
def test_random_word():
    # Defines the list for the test program
    word_list = ["Anchovies", "Artichoke", "Bacon", "Basil", "Chicken", "Feta", "Garlic", "Ham", "Jalapenos", "Mozzarella", "Mushrooms", "Olives", "Onion", "Parmesan", 
             "Peppers", "Pepperoni", "Pineapple", "Ricotta", "Sausage", "Spinach", "Tomato"]

    # Reviews the random word the "guess the word" game selected
    random_word = guess_the_word.random_word(word_list)

    # Confirms whether the word is present on the list
    assert random_word in word_list, "Confirmed random word is present on predefined list"

# This function will test whether the programmy correctly assessed whether the user guessed correctly/incorrectly
def test_guessed_wor():
    random_word = "Anchovies"
    guessed_word = "Anchovies"

    # Tests whether the guessed word in the "guess the word" game is actually the randomly selected word
    test = guess_the_word.guessed_word == guess_the_word.random_word

    # Confirms whether the guessed word is accurate
    assert test is True, "Confirmed user's response was assessed correctly"
