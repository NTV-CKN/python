result = []

while True:
    choice = input("Press 1 to exit\nPress 2 to convert dec to bin\n")
    if (choice == "1"):
        break
    elif (choice == "2"):
        dec = input("Enter your num dec ")
        dec = int(dec)
        if (dec <= 0):
            print("dec cannot negative or zero")
        else:
            save = dec
            result.clear()
            print("ss", save)
            while save != 0:
                print("%", (save % 2), "/", (save/2))
                result.append(save % 2)
                save = int(save / 2)
            resultStr = ""
            # retrieve item in result
            for item in range(len(result) - 1, -1, -1):
                print("index", item, "value", result[item])
                resultStr += str(result[item])
            print("Result", resultStr)
