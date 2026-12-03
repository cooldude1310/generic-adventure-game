import os
import time
import random



def clrscreen():
    if os.name == "nt":
        os.system('cls')
    else:
        os.system("clear")

def wait(clear=False,waitTime=3.5):
    time.sleep(waitTime)
    if clear == True:
        clrscreen()

def loading(loadtime=random.randint(1,15), enabled=True):
    if enabled == True:
        loadicons = ["|","/","--","\\"]
        for i in range(0,loadtime):
            for x in loadicons:
                clrscreen()
                print(f"Loading {x} \n {loadtime - i - 1} seconds remaining")
                time.sleep(1 / len(loadicons))

#def verification(user):
#    method = 0
#    while True:
#        clrscreen()
#        print("How would you like to verify your account?")
#        print("""
#    1. Password
#    2. Email
#    3. SMS
#    4. Call
#    5. Chess Match
#    6. Leave

#**Please enter a number 1-6**
#    """)
#    try:
#        method = int(input("").strip())
#           break
#    except ValueError:
#        print("Please enter a valid whole number.")

#verification("Rocky")