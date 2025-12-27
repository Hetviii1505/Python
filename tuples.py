# manipulating tuples
countries = ("India","Australia","Germany","England","Italy")
temp = list(countries)
temp.append("Finland")
temp.pop(3)
temp[1] = "Russia"
countries = tuple(temp)
print(countries)

tup = (1,3,2,4,5,3,2,6,7,8,3)
print(tup)
a = tup.count(3) # no.of occurences of 3
print(a)
b = tup.index(3) # 1st index 
print(b)
c = len(tup)
print(c)
