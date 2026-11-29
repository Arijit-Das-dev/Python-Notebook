# ==========================
# Set
# ==========================
"""
Key Features of set :

- Unordered                 <- There is no defined order.
- Unchangeable              <- Once it's created, it can not be changeable
- do not allow duplicates   <- Allows only unique items

"""

myset = {"apple", "cherry", "banana"}
print(myset)


# duplicates not allowed
thisset = {"apple", "cherry", "banana", "cherry"}
print(thisset)

# True and 1 , False and 0 considered the same
check = {True, 1, False, 0}
print(check)

# get the length of set
print(len(myset))


# can be any data type
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}


# can contain multiple data types
set4 = {"banana", True, 12.0}
print(set4)


# get the type
print(type(myset))


# to make a set we have to use set() constructor and a tuple inside it.
example = set(("apple", "banana", "cherry"))
print(example)