dict = {}

while True:
    print(
        "<=============================>",
        "Press 1 to add a new word",
        "Press 2 to search word",
        "Press 3 to update the meaning of a word",
        "Press 4 to remove a word",
        "Press 5 to clear all",
        "Press 6 to show all",
        "Press 7 to exit",
        "<===============================>",
        sep="\n"
    )
    choose = int(input("Your choose: "))
    if (choose == 1):
        key = input("Your word: ")
        dict[key] = input("Meaning: ")
    elif (choose == 6):
        for word, mean in dict.items():
            print(word, ": ", mean)
    elif (choose == 2):
        search = input("Searching: ")
        print("Your result: ", dict[search])
    elif (choose == 3):
        searching = input("Your word: ")
        if (dict.get(searching) is None):
            print("Cannot found!")
        else:
            means = input("Your update: ")
            dict[searching] = means
    elif (choose == 4):
        searching = input("Your word: ")
        if (dict.get(searching) is None):
            print("Cannot found!")
        else:
            dict.pop(searching)
            means = print("Remove successfully!")
    elif (choose == 5):
        dict.clear()
    elif (choose == 7):
        break
