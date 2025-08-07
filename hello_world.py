sp = " "
str1 = "Hello"
str2 = "world"
greeting = str1 + sp + str2
mulLi = '''<li>
<ol>
<ul>
<dl>'''
str3 = "AHIHI\n"
repeatStr = str3*10

print(greeting, mulLi, repeatStr, sep="\n")

if str1 in "Hello world":
    print("contain_yes".upper())

infix = "INFIX"
size = len(infix)
print(len("INFIX"))
while len(infix) != 0:
    index = infix.find("I")
    if (index != -1 and size == 1):
        print("find I at index 0")
        infix = ""
    elif (index != -1 and index < size - 1):
        print("find I at index", index, "with string curr", infix)
        infix = infix[index + 1:size]
    else:
        print(infix)
        break
infix = "INFIX"
print(infix.replace("INFIX", "XIFNI"), infix)
print(infix.split("I"))
print("{0} + {1} = {2}".format(1, 2, 3))
