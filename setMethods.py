cities = {'Tokyo','Seoul','Delhi','Madrid'}
print(cities)
cities2 = {'Berlin','NY','Sydney','Tokyo'}
print(cities2)
# union() --> returns a new set
newSet = cities.union(cities2)
print(newSet)
# update() --> adds item into the exsiting set from another set
cities.update(cities2)
print(cities)
# intersection() and intersection_update() --> returns coomon in both
cities.intersection_update(cities2)
print(cities)
# symmetric_difference() and symmetric_difference_update() --> AuB - AnB
cities.symmetric_difference_update(cities2)
print(cities)
# No element in common: isdisjoint() --> checks if items of a set are present in another set or not. Returns flase -> if present else returns true
# Super Set: issuperset() --> Checks if all items of a set are present in OG set. Returns true --> all items are present else false
# issubset()
S1 = {0,1,2,3,4,5,6,7,8,9}
S2 = {2,4,6,8}
print(S1.isdisjoint(S2))
print(S1.issuperset(S2))
print(S2.issubset(S1))
# reamove() and discard() 
S1.remove(3) # discard(3) both will remove
print(S2)
S1.discard(10) # No error
print(S1)
# S1.remove(10) # trows an error
print(S1)
# pop() --> is used to remove the last element of the set but the catch is that we don't know which element is popped as set is unordered 
newSet.pop()
popItem = newSet.pop() # we can asign pop() to some var to access poped element 
print(popItem)
# del --> it is not a method it's a keyword and is used to delete a set
# clear() --> removes all theh elements of a set 
del S2
# print(S2) throws error as S2 is deleted 
S1.clear()
print(S1) # O/P set() --> returns empty set
# check if item exixts
if 'Delhi' in cities:
    print("Delhi is present")
else:
    print("Delhi is absent")