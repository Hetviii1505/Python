# Explicit TypeCasting
a = "15"
b = 7
num = int(a) # throws an error is a is not a valid integer eg: a = "abc"
sum = num + b
print("The sum of both numbers is:",sum)

# Implicit TypeCasting 
x = 15
y = 10.5
add = x + y 
print(add)
print(type(add)) #int --> float