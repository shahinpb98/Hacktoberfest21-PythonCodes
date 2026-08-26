from utils.prompts import prompt_letter
from utils.wordgames import is_solved, mask_word, random_word
# library that we use in order to choose
# on random words from a list of words
 
name = input("What is your name? ")
# Here the user is asked to enter the name first
 
print("Good Luck ! ", name)
 
words = ['avengers', 'spiderman', 'batman', 'superman',
         'blackwidow', 'hulk', 'antman', 'justiceleague',
         'captainamerica', 'ironman', 'thor', 'hungergames']
 
# Function will choose one random
# word from this list of words
word = random_word(words)
 
 
print("Guess the characters")
 
guesses = ''
 
# any number of turns can be used here
turns = 12
 
 
while turns > 0:
     
    mask = mask_word(word, guesses)
    for char in mask:
        print(char)

    if is_solved(word, guesses):
        # user will win the game if failure is 0
        # and 'You Win' will be given as output
        print("You Win")
         
        # this print the correct word
        print("The word is: ", word)
        break
     
    # if user has input the wrong alphabet then
    # it will ask user to enter another alphabet
    guess = prompt_letter("guess a character:")
     
    # every input character will be stored in guesses
    guesses += guess
     
    # check input with the character in word
    if guess not in word:
         
        turns -= 1
         
        # if the character doesn’t match the word
        # then “Wrong” will be given as output
        print("Wrong")
         
        # this will print the number of
        # turns left for the user
        print("You have", + turns, 'more guesses')
         
         
        if turns == 0:
            print("You Loose")
