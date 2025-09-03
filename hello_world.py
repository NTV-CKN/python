def greeting1(fullName):
    print("Hello ", fullName, "!", sep="")


def greeting2(**fullName):
    print(fullName["middleName"], fullName["firstName"],
          fullName["lastName"], sep="\n")
    for key, value in fullName.items():
        print("Key:", key, " - value:", value)


def sum(*numbers):  # numbers is tuple
    result = 0
    for number in numbers:
        result += number
    print("*numbers:", numbers, "\nSum is:", result)


def fibonacci(number):
    if (number == 0 or number == 1):
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


def gcd(a, b):
    if (a == 0 and b == 0):
        return None
    if (a == 0):
        return b
    if (b == 0):
        return a

    saveA = a
    saveB = b
    if (a < 0):
        saveA *= -1
    if (b < 0):
        saveB *= -1

    if (saveA > saveB):
        return solve(saveB, saveA)
    elif (saveA < saveB):
        return solve(saveA, saveB)
    else:
        return saveA


def gcd2(a, b):
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        return None
    if a == 0:
        return b
    if b == 0:
        return a
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
    return a


def solve(endPoint, number):
    for i in range(endPoint, 0, -1):
        if ((number % i) == 0 and (endPoint % i) == 0):
            return i
    return 0


greeting1("Nguyen Truong Vu")

greeting2(middleName="Truong", lastName="Vu", firstName="Nguyen")

sum(1, 2, 3, 4, 5, 6, 7, 8)

print(fibonacci(0))
print(fibonacci(1))
print(fibonacci(6))
print(fibonacci(9))

print(gcd(8, 0))       # == 8
print(gcd(0, 0))       # == None
print(gcd(0, 8))       # == 8
print(gcd(6, 9))       # == 3
print(gcd(10, 5))      # == 5
print(gcd(7, 13))      # == 1
print(gcd(-12, 18))    # == 6
print(gcd(12, -18))    # == 6
print(gcd(-12, -18))   # == 6
print(gcd(123456, 789012))  # == 12
print(gcd(1000000000, 500000000))  # == 500000000
print(gcd(35, 77))  # == 7

print("gcd2")

print(gcd2(8, 0))       # == 8
print(gcd2(0, 0))       # == None
print(gcd2(0, 8))       # == 8
print(gcd2(6, 9))       # == 3
print(gcd2(10, 5))      # == 5
print(gcd2(7, 13))      # == 1
print(gcd2(-12, 18))    # == 6
print(gcd2(12, -18))    # == 6
print(gcd2(-12, -18))   # == 6
print(gcd2(123456, 789012))  # == 12
print(gcd2(1000000000, 500000000))  # == 500000000
print(gcd2(35, 77))     # == 7
