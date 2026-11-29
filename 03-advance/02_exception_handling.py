# ==========================================
# EXCEPTION HANDLING
# ==========================================

"""
Types of Errors :

    - ValueError    <- right type, wrong value
    - TypeError     <- wrong type
"""

# Basic syntax
try:
    a = int(input("Enter a number : "))
    print(a)

except Exception as e:
    print(e)