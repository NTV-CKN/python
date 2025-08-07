fruits = ["bananer", "apple", "sam", "blue"]
for fruit in fruits:
    print(fruit)
for i in range(len(fruits)):
    print(fruits[i])
for i in range(10, 0, -1):
    print(i)

for i in range(1, 11, 1):
    for j in range(1, 11, 1):
        print(i, "x", j, "=", i*j)
    print("=================")