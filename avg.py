def avg(*num):
    sum = 0
    for i in num:
        sum = sum + i
    print("The average is :")
    return sum / len(num)
c = avg(1,2)
print(c)