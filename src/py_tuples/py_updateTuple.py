'''
Tuple are unchangeable, meanung that you cannot change, add or remove items once the tuple is created
but there are some workarounds '''

myfruits = ("apple","banana","orange")
mylist_fruits = list(myfruits)
mylist_fruits[1] = "kiwi"
print(mylist_fruits) #convert tuple to list to change the value and with that value we can change back to tuple 

myfruits = tuple(mylist_fruits)
print(myfruits)


#Adding elements in tuple;
#same like converting it to list and then add the value and convert back to tuple 
#add element 
myfruits = list(myfruits)
# print(id(myfruits)) #refernce value 
myfruits.extend(["pineapple","strawberry"])
myfruits = tuple(myfruits) 
# print(id(myfruits)) #refernce value 
print(myfruits)

#same to remove items from the tuple change to list and then remove the element and convert it to list 
#delete element
myfruits = list(myfruits)
myfruits.pop()
myfruits = tuple(myfruits)
print(myfruits)
