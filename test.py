def proceed( number: str) -> str:
    result = ""
    for i in range(0, len(number), 1):
        charAt = number[i]
        if (charAt != '-' and charAt != " "):
            result += charAt
    return result

print(proceed("123 2-2"))