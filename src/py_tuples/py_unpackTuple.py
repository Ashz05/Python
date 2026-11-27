'''
Unpacking tuples

when we create a tuple, we assing values to it. this is called packing'''
fruits = ("apple","banana","orange")
print("Packed tuple: ", fruits)

#Unpacking: 
#There are 3 elements in the tuples we can assign it to 3 variables is called unpacking 

(fruit1, fruit2 ,fruit3) = fruits
print("First Element in tuple: ",fruit1)
print("Second Element in tuple: ",fruit2)
print("Third Element in tuple: ",fruit3)


#what if we have more values to unpack 
#Lets consider we have more values to unpack or there are more than values which we might not know;

#then we can use * symbol to unpack the values from the tuple 

#Let's consider numbers 

numbers = (1,2,3,4,5,6,7,8,9)

#there are multiple ways to sepearte values by using * asterisk 
# * (asterisk) produce list values 
first, *mid, last = numbers
middle_index = int(len(mid) / 2)
print("The middle Element of the of the list is: ",mid[middle_index])
print("The first element: ",first)
print("The middle of the element: [Produce list values]: ",mid)
print("The Last element: ",last)





