# ==========================
# recursion
# ==========================

"""
- When a function call itself until it reaches a base condition then it is called recursion.
"""

# print 1 to 5
def functions(n):
    if n == 0:
        return
    functions(n-1)
    print(n)

functions(n=5)

# factorial of a given number
def factorial(n):

    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)
print(factorial(5))