classroom = {"Ahihi", "God", "Signaltin", "Saguration", "Depen"}
#{"Ahihi", "Hoho", 1, "Signaltin", 2, 3, 4, "Huhu",5, 6, 7, 8, 9, 10, 11, 12}
print((classroom))

for x in classroom:
    print(x)

classroom.add("Hi")
classroom.update([13, "Hello", "Hello"])
print((classroom))
print(classroom.remove("Hello"), classroom)
print((classroom).discard("Hello"), classroom) #Skip
print(classroom.pop(), classroom)
print(classroom[2])
del classroom
print(classroom) #not defined