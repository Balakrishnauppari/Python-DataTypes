## Boolean is a data type that can be either True or False ##
# 1-2. Basic True / False
b1 = True
b2 = False

# 3-5. Comparison operators
x = 10
y = 20
b3 = x > y
b4 = x < y
b5 = x == y

# 6-8. Logical operators
p = True
q = False
b6 = p and q
b7 = p or q
b8 = not p

# 9-10. Boolean conversion
b9 = bool(0)        # False
b10 = bool(123)     # True

# 11-12. Boolean with strings
b11 = bool("")      # False
b12 = bool("Python") # True

# 13. Boolean with list
b13 = bool([])      # False

# 14. Boolean with tuple
b14 = bool((1, 2))  # True

# 15. Boolean from function
def is_positive(n):
    return n > 0

b15 = is_positive(-5)  # False

# FINAL PRINT – all 15 booleans
print(b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15)
print(type(b1))
print(type(b2))
print(type(b3))
print(type(b4))
print(type(b5))
print(type(b6))
print(type(b7))
print(type(b8))
print(type(b9))
print(type(b10))
print(type(b11))
print(type(b12))
print(type(b13))
print(type(b14))
print(type(b15))
