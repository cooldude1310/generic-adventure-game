commands = {
    "help":{
        'action':"list avalable commands and what they do",
        'usage':"help"
    },
 #   "man":{
 #       'action':"explain in detail what a specific command does and its syntax"
 #   },
    "clear":{
        'action':"clears the screen.",
        'usage':"clear"
    },
    "exit":{
        'action':"exit your current shell.",
        'usage':"exit"
    },
    "ssh":{
        'action':"remote shell into another computer.",
        'usage':"ssh <remote username>@<remote ip address>"
    },
    "sudo pacman -S":{
        'action':"install packages and other software.",
        'usage':"sudo pacman -S <package name>"
    },
}
installedgames = []
pkgs = []


def pacman(package):
    if not package in pkgs:   
        print("resolving dependencies...")
        time.sleep(.125)
        print("looking for conflicting packages...")
        time.sleep(.125)
        print()
        print(f"Packages (1) gameshore-26.12.1")
        print()
        print(f"Total Installed Size: {random.uniform(1.3,5.79):.2f} GiB")
        print()
        proceed = input(":: Proceed with installation? [Y/n]").strip().capitalize()
        if proceed == "N":
            return
        else:
            print(f"(1/1) checking keys in keyring      [{hashtags}] 100%")
            time.sleep(.125)
            print(f"(1/1) checking package integrity        [{hashtags}] 100%")
            time.sleep(.125)
            print(f"(1/1) loading package files     [{hashtags}] 100%")
            time.sleep(.125)
            print(f"(1/1) checking for file conflicts       [{hashtags}] 100%")
            time.sleep(.125)
            print(f"(1/1) checking avalable disk space      [{hashtags}] 100%")
            time.sleep(.125)
            print(":: Processing package changes")
            time.sleep(.25)
            print(f"(1/1) installing {package}")
            time.sleep(.125)
            print(":: Running post-transition hooks...")
            time.sleep(.125)
            print("(1/4) Arming ConditionNeedsUpdate...")
            time.sleep(.125)
            print("(2/4) Refreshing PackageKit...")
            time.sleep(.125)
            print("(3/4) Updating icon theme caches...")
            time.sleep(.125)
            print("(4/4) Updating the desktop file MIME type cache...")
            time.sleep(.125)
            time.sleep(.125)
            pkgs.append(package)

   
def help():
    for i in commands:
        if i != "gs":
            print(f"{i}")
            print(f"    run the command {i} to {commands[i]['action']}")
            print()
            print(f"    Usage: {commands[i]['usage']}")
            print()
        else:
            print("gs")
            print("    run the command gs to install games.")
            print()
            print("    Usage:")
            print("    gs -l to list all games")
            print("    gs -i <game name>")

def man(comm):
    print("access and print manpage for command <comm> from respective .txt")

def genie():
    print("Hey! I see you need to know something. What can I help you with?")
    utils.wait()
    print("**options**")
    question = str(input(":")).strip().capitalize()  


def terminal(user,device):
    print("welcome to msh!\nfor a list of commands, type help")
    while True:
        prompt = input(f"[{user.lower()}@{device}] ~ ").strip()
        if prompt == "":
            print()
        else:
            lprompt = prompt.split()
            mcomm = lprompt[0]
            if prompt == "help":
                shell.help()
            elif "ssh rocky@192.168.42.73" == prompt:
                time.sleep(.125)
                terminal("rocky","portable-earth-thinking-machine")
            elif "genie" == mcomm:
                genie()
            elif "man" == mcomm:
                shell.man(prompt.split())
            elif "clear" == mcomm:
                utils.clrscreen()
            elif "exit" == mcomm:
                return
            elif user == "rocky" and prompt == "sudo pacman -S gameshore":
                pacman("gameshore")
            elif "gameshore" in pkgs and mcomm == "gs":
                if lprompt[1] == "-l" or lprompt[1] == "--list":
                    print("list of games that can be installed and their descriptions. ")
                elif lprompt[1] == "-i" or lprompt[1] == "--install":
                    installedgames.append[lprompt[2]]
            else:
                print(f"msh: command not found: {mcomm}")