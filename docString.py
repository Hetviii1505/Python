""" Python Doc trings are the string literals that appear right after the definition of the 
function, method, class or module""" # not coomments not ignored by python interpreter
def square(n):
    '''Takes in an integer n, returns the square of n'''
    return n*n
num = int(input("Enter a number :"))
square(num)
print(square.__doc__)
print(num)
