#creating a dictionary: key:value pair
info={
  'date':'5/12/2026',
  'time':'5:00',
  'subject':'birthday',
}
#printing the key's value
#dictionary[key] will give you values
print(info['time'])
# printing all the keys
print(info.keys())
#printing all the values
print(info.values())

#printing keys and values
for key in info.keys():
  print(key+':'+info[key])
  
#checking if a key is in the dictionary
if 'year' in info:
  print('key is available')
else:
  print('key is not available')

#adding a new key value into dictionary
info['day']='Tuesday'
info['?']='?'
print(info)

#taking away a key from the dictionary
del(info['?'])
print(info)

#changing a key's value
a=input('What is the subject of the event?')
info['subject']=a
print(info)