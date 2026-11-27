'''
Tuple 

Tuple are used to store multiple items in a single variable. 
Tuple is one of 4 built in datatypes in python to store collection of data, the other 3 are List, Set, and Dicitionary
A Tuple is collection which is ordered and unchangeable(immutability)
'''

thistuple = ("Apple",1,"Rico",["Moss","Linclon"])
print(thistuple) # now as we know once tuple is immutable that means can't be changed once it initailised, then see the below code 

thistuple[3][0]= "Risha"
print(thistuple) #But you can see the value inside the list is changed, even though tuple is immutable, the primitive types can't be changed but if there are non-primitive datatypes they follow their qualities

# thistuple[0] = "Mango" #Object assignment is not supported for tuple : TypeError


#Access Tuple Items 

thistuple = ("apple","banana","cherry")
print(thistuple[1])


#Negative indexing 
print(thistuple[-1])

#same like list, slicing can be do same like in tuple 
#The index represents element in an tuple 
print(thistuple[-3:-1]) #Forward indexing 

#backward indexing 
print(thistuple[::-1])
