list1 = []
list2 = list()
print("type of list1", type(list1), ", type of list2", type(list2))

colors = ["red", "green", "orange"]
print(colors, "index = 0", colors[0])
print(colors[0:2])  # [x:y] => from x to y-1
colors[2] = "yellow"
# colors[3] = "violet"
colors.append(123)
colors.insert(0, "black")
print(colors)
colors[len(colors):] = ["sam", "blue"]
print(colors)
print(colors.count("red"))
if("black" in colors):
    colors.remove("black")
else:
    print("cannot remove")
print(colors)