# Match Case ---> Switch Case
a = int(input("Enter a number: "))
# a is to be matched
match a:
    # if a is 0
    case 0:
        print("zero")
    # is a is 15
    case 15:
        print("It's a match :)")
    #You can add if statement with default case
    case _ if a>15:
        print(a,"is greater than 10")
    #Default case
    case _:
        print("You entered",a)



