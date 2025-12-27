# if - else
a = int(input("Enter your age: "))
print("Since, your age is",a)
if(a>18):
    print("You can drive :)")
else:
    print("You cannot drive :(")
print("Follow driving rules")    

# elif ---> checks every if statement until condition is true
num = int(input("Enter a number: "))
if(num<0):
    print("Negative number")
elif(num>0):
    print("Zero")
elif(num==15):
    print("special number")
else:
    print("Number is Posistive")

# Nested if else