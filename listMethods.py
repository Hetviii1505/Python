# List comprehension
num = [i for i in range(11)]
print(num)

# List Methods
num.append(15) # adds one element at the end
print(num)
num.sort() # sorts in ascending order 
print(num)
num.sort(reverse=True) # sorts in descending order
print(num)
num.reverse() # Reverses the list
print(num)
num.insert(4,12) # inserts an element at index
print(num)
num.index(8) # returns the index of the first occurence of the list item
print(num)
num.remove(3) # removes first occurence of element
print(num)
num.pop(6) # removes element at index 6
print(num)
new = num.copy() # copy list into another var
print(new)
a = [100,200,300,400,500]
num.extend(a) # adds entire list to another list 
print(num)
x = a + new # concatenating two lists
print(x)