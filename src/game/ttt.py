#ttt is not tung tung tung sahur it's tic tac toe


import random
import utils

positions = [0,1,2,3,4,5,6,7,8,]


def play():
    utils.clrscreen()
    for i in [0,3,6]:
        print(f'{positions[0+i]}|{positions[1+i]}|{positions[2+i]}')
        if not i == 6:
            print("_____")
play()