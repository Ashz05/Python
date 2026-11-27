#Python - Loop Tuples 

'''Loop through a tuple'''
thistuple = ("apple","banana","cherry")

print(thistuple)

#using range loop 
print("Using for loop in range")
for i in range(len(thistuple)):
    print(thistuple[i])
print()

#using while loop 
print("Using While loop")
i : int = 0 
while i < len(thistuple):
    print(thistuple[i])
    i += 1 
print() 

def checkElement(entity : str) -> str:
    for elem in thistuple:
        if elem == entity:
            return f"Element present in Tuple:\nat the index: {thistuple.index(elem)}"
    return f"Element not present in the Tuple: -1"

print(checkElement("cherry"))