sex = ("Female", "Male")
classroom = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
fruit = ("Apple", "Banana", "Apple", "Orange", "Durian")

print("Type of sex is", type(sex))
print(classroom[0:2])
# classroom[0] = 13 #'tuple' object does not support item assignment

for x in fruit:
    print(x)

concatTuple = (1, 2, 3) + ("Demand", 4, 5)
print(concatTuple)

multipleTuple = (1, 2, 3) * 3
print(multipleTuple)

#print("max", max(concatTuple), "min", min(concatTuple)) #not supported between instances of 'str' and 'int'
print("max", max(sex), "min", min(sex) )
print("max", max(classroom), "min", min(classroom), sum(classroom))

list = sorted(classroom, reverse=True)
print(list)