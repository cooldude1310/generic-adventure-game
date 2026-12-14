#ttt is not tung tung tung sahur it's tic tac toe


import random
import utils

pos = [0,1,2,3,4,5,6,7,8]

def checkforend():
    #check for left vertical
    if pos[0] == pos[3] and pos[0] == pos[6]:
        if pos[0] == "X":
            return True
        else:
            return False
    #check for middle vertical
    elif pos[1] == pos[4] and pos[1] == pos[7]:
        if pos[1] == "X":
            return True
        else:
            return False
    #check for right vertical
    elif pos[2] == pos[5] and pos[2] == pos[8]:
        if pos[2] == "X":
            return True
        else:
            return False
    #check for top row
    elif pos[0] == pos[1] and pos[0] == pos[2]:
        if pos[0] == "X":
            return True
        else:
            return False
    #check for middle row
    elif pos[3] == pos[4] and pos[3] == pos[5]:
        if pos[3] == "X":
            return True
        else:
            return False
    #check for bottom row
    elif pos[6] == pos[7] and pos[6] == pos[8]:
        if pos[6] == "X":
            return True
        else:
            return False
    #check for negative sloped diagonal
    elif pos[0] == pos[4] and pos[0] == pos[8]:
        if pos[0] == "X":
            return True
        else:
            return False
    #check for positive sloped diagonal
    elif pos[2] == pos[4] and pos[2] == pos[6]:
        if pos[2] == "X":
            return True
        else:
            return False

def bot():
    while True:
        botchoice = random.randint(0,8)
        if botchoice in pos:
            pos[botchoice] = "Y"

def play():
    while True:
        if checkforend() == True:
            print("Congrats! You win!")
        elif checkforend() == False:
            print("You loose l bozo")
        utils.clrscreen()
        for i in [0,3,6]:
            print(f'{pos[0+i]}|{pos[1+i]}|{pos[2+i]}')
            if not i == 6:
                print("-----")
        choice = int(input("Enter a valid number currently shown on the grid\n:").strip().lower())
        if choice in pos:
            pos[choice] = "X"
        bot()

play()