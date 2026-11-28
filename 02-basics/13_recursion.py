# ==========================
# recursion
# ==========================

"""
- When a function call itself until it reaches a base condition then it is called recursion.

Recursion Types :
    - Head recursion
    - Tail recursion
"""

# example
count = 1
def greet():
    global count
    if count == 5:
        return
    print("hello world")
    count += 1
    greet()

greet()