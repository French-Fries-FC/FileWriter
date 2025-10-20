import os
import random


directory = ""
fileName = ""


def PrintGoku():
    print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⠉⠙⢻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⡿⠿⠿⠿⢿⡿⣿⡆⠀⠀⠹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⣦⣄⠀⠀⠈⠻⣗⠀⠀⠀⢳⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠈⠀⠀⠀⠀⠀⠉⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⠟⠋⠁⠀⠑⠢⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣷⣶⣦⣄⡀⠀⠀⠀⠀⠀⠀⣠⠆⠀⢀⡀⠀⠀⠓⠉⠉⢉⣙⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⠿⠝⠦⠄⡀⠀⠀⠀⣱⡇⠀⣪⡆⠀⠀⢀⠤⠚⠿⠿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⣷⣶⣤⣀⢰⠀⢰⣀⡻⠣⠞⣡⣤⢂⠇⢀⠠⢴⣶⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⣁⣀⠀⣾⣿⢻⣿⣿⣏⣁⣀⣤⣬⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⣟⡯⡶⡈⠿⣤⣟⣯⣯⣟⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
    print("⣿⣿⣿⣿⠿⠟⠋⠉⠀⠘⠁⣞⣃⣱⡱⠴⢻⣹⣿⣎⢻⡶⣼⠙⢛⢿⣿⣿⣿⣿")
    print("⣿⣿⣯⣦⣄⡀⠀⠀⠀⠀⠀⠀⠻⢿⣿⡖⣿⡿⣟⣽⡿⢳⣿⠀⢸⣠⣿⣿⡻⣿")
    print("⣿⠋⠸⣿⢸⣿⣇⠀⠀⠀⠀⠂⠠⠍⢛⣿⠿⠟⠋⢁⣠⣿⣿⣠⣿⣿⣿⣿⢏⢿")
    print("⠃⠀⣴⡿⠸⡇⢻⡄⠠⣄⠀⠀⠀⠀⠀⠀⣀⢀⣠⡾⣿⣿⣿⣿⣿⡏⣿⠟⣿⣏")
    print("⡇⠀⢜⠣⠀⠃⠀⠻⣄⢻⢿⣶⣤⣀⣀⣤⠶⢛⣩⠞⠉⣾⣿⣿⣿⠁⠉⠀⣯⢿")
    print("⠁⢸⣷⣤⣤⣀⠀⠀⠙⣾⣧⡈⠉⠉⢉⣠⡴⠟⠁⢀⣼⣿⣿⣿⣏⣤⣶⣶⣿⣿")


print("Welcome to ADVANCED File Writer")
print("Copywrite © 2025 by Benjamin Snyder")
PrintGoku()


while True:
    print("------------------------------")
    pIn = input(directory + "> ").strip()


    if pIn.startswith("cd "):
        line = str.removeprefix(pIn, "cd ").strip()
        directory = line


        if directory.endswith("\\") == False:
            directory = directory + "\\"


        print("{" + directory + "} has been set as the directory.")


    elif pIn.startswith("cf "):
        line = str.removeprefix(pIn, "cf ").strip()
        fileName = line
        print("{" + fileName + "} has been set as the selected file name.")


    elif pIn.startswith("create "):
        fileName = str.removeprefix(pIn, "create ")
        path = os.path.join(directory + fileName)


        try:
            with open(path, "x") as file:
                pass
            print(f"{path} has been created.")
        except FileExistsError:
            print(f"{path} already exists.")


    elif pIn.startswith("write a "): # Append
        text = pIn.removeprefix("write a ")
        path = os.path.join(directory, fileName)


        try:
            with open(directory + fileName, "a") as file:
                file.write(text + "\n")
                print("File wrote to")
        except FileNotFoundError:
            print("No file was found.")


    elif pIn.startswith("write w "): # Overwrite
        text = pIn.removeprefix("write w ").strip()
        path = os.path.join(directory, fileName)


        try:
            with open(directory + fileName, "w") as file:
                file.write(text + "\n")
                print("File wrote to")
        except FileNotFoundError:
            print("No file was found.")
   
    elif pIn == "read":
        path = os.path.join(directory, fileName)
        try:
            with open(path, "r") as file:
                content = file.read()
                print("File contents:\n" + content)
        except FileNotFoundError:
            print("File not found. Please create or select a file first.")


    elif pIn == "delete":
        path = os.path.join(directory, fileName)
        try:
            os.remove(path)
            print(f"{path} has been deleted.")
        except FileNotFoundError:
            print("File not found.")
        except PermissionError:
            print("Permission denied. Cannot delete the file.")
        except Exception as e:
            print(f"An error occurred: {e}")

    elif pIn == "help":
        print("[cd] - changes the selected directory")
        print("[cf] - changes the selected file under the name and extension")
        print("[create] - creates a file in the selected directory under the given name")
        print("[write][mode] - writes to the selected file if able, given a string.\n(a) - adds to the end of the file\n(w) - overwrites the file")
        print("[read] - prints out the selected files contents if able")
        print("[delete] - deletes the selected file")

        print("[goku] - prints goku for support")

    elif pIn == "goku":
        PrintGoku()


    else:
        print("Invalid command.")
        if random.randint(1, 4) == 4:
            print("Use the 'help' command for commands to use.")



