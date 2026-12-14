#ttt is not tung tung tung sahur it's tic tac toe


import random
import utils

pos = [0,1,2,3,4,5,6,7,8,]

def checkforend():
    #check for left vertical
    if pos[0] == pos[3] and pos[0] == pos[6]:
        if pos[0] == "X":
            return "W"
        else:
            return "L"
    #check for middle vertical
    elif pos[1] == pos[4] and pos[1] == pos[7]:
        if pos[1] == "X":
            return "W"
        else:
            return "L"

def play():
    while True:
        utils.clrscreen()
        for i in [0,3,6]:
            print(f'{pos[0+i]}|{pos[1+i]}|{pos[2+i]}')
            if not i == 6:
                print("_____")
        checkforend()
play()