a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
# Short Hand if else
print(a,">",b) if a>b else print(a,"=",b) if a==b else print(b,">",a)