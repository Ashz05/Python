#Python - Join Tuples 

#Join two tuples 
#To join two or more tuples you can use the + expression 

tuple1 = ("a","b","c")
tuple2 = (1,2,3)

tuple3 = tuple1 + tuple2
print(tuple3)

#we can also add tuple in different way 

tuple3  = tuple1.__add__(tuple2)
print(tuple3) #dunder method 

#multiply tuples: 
tuple3 = tuple3 * 2 
print(tuple3)