import random


def ask_level():
    while True:
        try:
            level = int(input('\nEnter dififculty level ( 1  |  2  |  3) : '))
        except ValueError:
            print('Please enter 1, 2 or 3.')
            continue
        if level == 1:
            return 9
        if level == 2:
            return 7
        if level == 3:
            return 5
        print('Please enter 1, 2 or 3.')


name = input('Enter your name: ')
print("welcome",name,"let's play hangman!!!\n")
lives = ask_level()
print(' ')
    
def run():
    L=['cushion','refrigerator','tennis','badminton','speaker','country','curtain','animal','movie','penguin','hamster','omnivore','alien','bullet','field','travel','huge','destroy','pastry']
    word = L[random.randint(0,len(L)-1)]

    list_word_1 = list(word)
    list_word_2 = list(word)


    for i in range(len(list_word_1)):
        list_word_1[i] = ' '

    print(lives,'lives remaining ')
    print(list_word_1)

    def play():
        global lives
        count = 0
        guess = input('Enter a letter: ')        

        for i in range(len(list(word))):
            if list_word_2[i]==guess:
                list_word_1[i]=guess
                count+=1

        if count==0:
            lives = lives-1

        print(lives,'lives remaining')

        if list_word_1==list_word_2:
            print('\ncongratulations you won !')
            print(list_word_2)
            ask = input('Do you want to play again ?')
            if ask == 'no':
                quit()
            elif ask=='yes':
                lives = ask_level()
                print(' ')
                run()
                
        
        elif lives==0:
            print('\nyou lost better luck next time !')
            print('the correct word is',word)
            ask = input('Do you want to play again ?')
            if ask == 'no':
                quit()
            elif ask=='yes':
                lives = ask_level()
                print(' ')
                run()
                
                

        print(list_word_1)

        play()

    play()

run()