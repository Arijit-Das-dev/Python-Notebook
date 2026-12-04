# ==========================================
# Iterable, Iterators, Generators
# ==========================================

"""
Step 1 - What does a python for loop actually do ?
- for x in [10, 20, 30]:
    print(x)

    

Step 2 - Iterable
- Iterable is any object that can loop over with for.
    - Examples: [list, tuple, str, dict, set, range, and files]

- An ietarable has __iter__() method.



Step 3 - Iterator
- Iterator has __next__() method
"""

# using for loop
for values in [10, 20, 30]:
    print(values)

# using iterator
x = [10, 20, 30]    # list object
new = iter(x)

print(next(new))