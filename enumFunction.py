'''Enumerate Function ---> Built in funtion in python that allows you to loop over a sequence 
(such as list dict or strings) and get the index and value of each element in the sequence
at the same time'''

fruits = ['apple','mango','kiwi','banana','strawberry','watermelon','pineapple','orange']
for index, fruit in enumerate(fruits):
    print(index, fruit)
    if(fruit == 'strawberry'):
        print("My favourite fruit :)")