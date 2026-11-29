# ==========================================
# EXCEPTION HANDLING
# ==========================================

"""
Types of Errors :

    - ValueError            <- right type, wrong value
    - TypeError             <- wrong type
    - ZeroDivisionError     <- can not divide by zero
    - IndexError            <- Index out of range
    - KeyError              <- key is missing in dictionary
    - FileNotFoundError     <- File does not exits
    - 
"""

# Basic syntax
try:
    a = int(input("Enter a number : "))
    print(a)

except Exception as e:
    print(e)


# ZeroDivisionError
try:
    print(10/0)

except ZeroDivisionError as z:
    print(z)


# ValueError
try:
    num = int(input("Enter a number : "))
    print(num)

except ValueError as v:
    print(v)


# TypeError
try:
    print(10+"c")

except TypeError as t:
    print(t)


# IndexError
nums = [1, 2, 3, 4, 5]
try:
    for i in range(0, 6):
        print(nums[i])

except IndexError as i:
    print(i)


# KeyError
data = {
    "id":1,
    "user":"alex"
}
try:
    print(data["name"])

except KeyError as k:
    print(k)


# FileNotFoundError
try:
    with open("file.txt", "r") as f:
        data = f.read()
        print(data)
        f.close()
except FileNotFoundError as fileError:
    print(fileError)


# you can create your own exception by inheriting from Exception
class BalanceError(Exception):
    pass

def withdraw(amount):
    balance = 5000
    if amount > balance:
        raise BalanceError("Dont have sufficient balance.")
    return

try:
    print(withdraw(6000))
except BalanceError as b:
    print(b)