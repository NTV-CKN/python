plusNumbers = lambda *numbers: scanAndPlus(numbers)
isOddNumber = lambda number: (number % 2) == 1


def power(a):
    return lambda b: b**a

power3 = power(3)
power2 = power(2)

def scanAndPlus(numbers):
    result = 0
    for number in numbers:
        result += number
    return result


print("Number = 9", isOddNumber(9))
print("Number = 2", isOddNumber(2))
print("Number = 0", isOddNumber(0))

print("plus numbers 1 2 3 4 5 6 7 8 = ", plusNumbers(1, 2, 3, 4, 5, 6, 7, 8))

print("7^2 = ", power2(7))
print("2^3 = ", power3(2))