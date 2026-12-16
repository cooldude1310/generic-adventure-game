#ttt is not tung tung tung sahur it's tic tac toe


import random
import utils

pos = [0,1,2,3,4,5,6,7,8]
avpos = pos

def getavalablepositions():
    avpos = [x for x in pos if isinstance(x, int)]

#0 = hasnt won yet
#-1 = lost
#1 = won
wincondition = 0
def checkforend():
    global wincondition
    #check for left vertical
    if pos[0] == pos[3] and pos[0] == pos[6]:
        if pos[0] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for middle vertical
    elif pos[1] == pos[4] and pos[1] == pos[7]:
        if pos[1] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for right vertical
    elif pos[2] == pos[5] and pos[2] == pos[8]:
        if pos[2] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for top row
    elif pos[0] == pos[1] and pos[0] == pos[2]:
        if pos[0] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for middle row
    elif pos[3] == pos[4] and pos[3] == pos[5]:
        if pos[3] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for bottom row
    elif pos[6] == pos[7] and pos[6] == pos[8]:
        if pos[6] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for negative sloped diagonal
    elif pos[0] == pos[4] and pos[0] == pos[8]:
        if pos[0] == "X":
            wincondition = 1
        else:
            wincondition = -1
    #check for positive sloped diagonal
    elif pos[2] == pos[4] and pos[2] == pos[6]:
        if pos[2] == "X":
            wincondition = 1
        else:
            wincondition = -1

def bot():
    getavalablepositions()
    if not avpos == []:
        while True:
            botchoice = random.randint(0,8)
            if botchoice in pos:
                if botchoice in avpos:
                    pos[botchoice] = "O"
                    utils.wait(False, random.randint(1,3))
                    return
def print_board():
    utils.clrscreen()
    getavalablepositions()
    for i in [0,3,6]:
        print(f'{pos[0+i]}|{pos[1+i]}|{pos[2+i]}')
        if not i == 6:
            print("-----")

def play():
    while True:
        checkforend()
        if wincondition == 1:
            print_board()
            print("Congrats! You win!")
            return wincondition
        elif wincondition == -1:
            print_board()
            print("You loose l bozo")
            return wincondition
        elif wincondition == 0:
            print_board()
            choice = int(input("Enter a valid number currently shown on the grid\n:").strip().lower())
            if choice in pos:
                pos[choice] = "X"
                bot()

play()