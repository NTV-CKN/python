'''
try:
    doSomething
except:
    handle error
else:
    doSomething if no exception occurs
finally:
    this always run 
'''

try:
    number = int(input("Enter your number: "))
    print("Number:", number)
except ValueError as ve:
    print("Value Error")
except Exception as e:
    print("an error occured:", e, type(e))
else:
    print("completed and not error")
finally:
    print("end")