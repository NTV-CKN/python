import random

drawBox = set()

while True:
    print("<=================================>",
          "Press 0 to end", "Press 1 to add a new phone number to the prize draw box",
          "Press 2 to remove a phone number from the prize draw box", "Press 3 to random",
          "Press any number to show draw box",
          sep="\n")
    choose = int(input("Your choose: "))
    if (choose == 0):
        break
    elif (choose == 1):
        phoneNum = input("Enter your phone number: ")
        drawBox.add(phoneNum)
    elif (choose == 2):
        phoneNum = input("Enter your phone number: ")
        drawBox.remove(phoneNum)
    elif (choose == 3):
        listBox = list(drawBox)
        result = listBox[random.randint(0, len(listBox) - 1)]
        drawBox.discard(result)
        print("The result of random is: ", result)
    else:
        print(drawBox)
