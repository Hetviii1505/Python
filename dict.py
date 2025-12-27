# dict ={key:value,...}
tsitp = {1:'Belly', 2:'Jeremaih', 3:'Conrad', 4:'Taylor', 5:'Steven', 6:'Susana'}
for key, value in tsitp.items():
    print(f"{key}: {value}")
info = {'Name':'Hetvi', 'Age':19, 'favColor':'Pink', 'CanDrive':True}
# update() --> updates the value of the key provided to it if the item already exists in dictionary, else it creates a new key value pair
info.update({'Age':20})
info.update({'DOB':'15/05/2005'})
print(info)
tsitp.clear()
print(tsitp,'Empty dictionary')
info.pop('Age') # removes a pair
print(info)
info.popitem() # removes the last key value pair
print(info)
del tsitp # del tsitp['Age']