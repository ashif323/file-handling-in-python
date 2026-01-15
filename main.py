from pathlib import Path

def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")


def createfile():
    try:
        readfileandfolder()
        name = input("please tell your file name :-")
        p = Path(name)

        if not p.exists():
            with open(p, 'w') as fs:
                data  = input("Enter Your Data here :-")
                fs.write(data)
            print(f"File '{name}' created successfully.")
        else:
            print(f"File '{name}' already exists. ")
    except Exception as err:
        print(f"An error occurred: {err}")


def readfile():
    try:
        readfileandfolder()
        name = input("Please enter which file you want to read :-")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            print(f"File '{name}' read successfully.")
        else:
            print(f"File '{name}' does not exists. ")
    except Exception as err:
        print(f"An error occured: {err}")


def updatefile():
    try:
        readfileandfolder()
        name = input("please enter which file you want to update :-")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of file:- ")
            print("press 2 for adding data in file:- ")
            print("press 3 for replacing/overwriting the data in file:- ")

            res = int(input("Enter your choice:-"))

            if res == 1:
                name2 = input("please enter new file name:-")
                p2 = Path(name2)
                p.rename(p2)

            if res == 2:
                with open(p, 'w') as fs:
                    data = input("Enter your data here:-")
                    fs.write(data)

            if res == 3:
                with open(p, 'a') as fs:
                    data = input("Enter your data here:-")
                    fs.write(data)
    
    except Exception as err:
        print(f"An error occured: {err}")


def deletefile():
    try:
        readfileandfolder()
        name = input("which file you want to delete :-")
        p = Path(name)
        if p.exists() and p.is_file():
            print(f"File {name} deleted successfully.")
        else:
            print(f"File '{name}' does not exists. ")
    except Exception as err:
        print(f"An error occured: {err}")
        
print("Press 1 for creating a file:-")
print("Press 2 for reading a file:-")
print("Press 3 for updating a file:-")
print("Press 4 for deleting a file:-")

check = int(input("Enter your choice:-"))

if check == 1:
    createfile()

if check == 2:
    readfile()

if check == 3:
    updatefile()

if check == 4:
    deletefile()