# ==========================
# Set union
# ==========================

# example 1
x = {1, 2, 3}
y = {4, 5, 6}
z = x.union(y)  

p = x | y       # same as using .union() method
print(z)
print(p)

# example 2
a = {1}
b = {2}
c = {3}

d = a | b | c
print(d)