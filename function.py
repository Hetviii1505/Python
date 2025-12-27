def greaterNum(x,y):
    if(x>y):
        print(a," is greater than ",b)
    elif(y>x):
        print(b," is greater than ",a)
    else:
        print("Both are equal")

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))

greaterNum(a,b)