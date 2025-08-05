import math

result = "True" if (5 > 3) else "False"  # AoThatDay
print(result)

x = input("Enter your number:")
x = int(x)
result = "Even" if (x % 2 == 0) else "Odd"
print(result)

if (x > 0):
    print("positive number")
elif (x < 0):
    print("negative number")
else:
    print("zero")

a = int(input("enter a = "))
if (a != 0):
    b = int(input("enter b = "))
    c = int(input("enter c = "))
    if (a+b+c == 0):
        print("a + b + c == 0 => x1 =", 1, ", x2 =", c/a)
    elif (a-b+c == 0):
        print("a-b+c==0 => x1 =", -1, ", x2 =", -c/a)
    else:
        delta = math.pow(b, 2) - 4*a*c
        if (delta < 0):
            print("no solution")
        elif (delta == 0):
            print("double root x1 = x2 =", -b/(2*a))
        else:
            print(
                "two distinct roots, x1 =",
                (-b - math.sqrt(delta)) / (2*a),
                ", x2 =", (-b + math.sqrt(delta))/(2*a)
            )
else:
    print("a == 0 => break")
