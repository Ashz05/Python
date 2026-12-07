#SETs are used to store multiple items in a single variable 

'''
Set is one of 4 built-in datatypes in python used to store collections of data, the other 3 ar elist, tuple, and dictionary, all with different 
qualities and usage

A set is a collection of which is unordered, unchangeable*, and unindexed
Note: Set items are unchangedable, but you can remove items and add new items.'''
this_set = {"apple","orange","banana"}
def access_set_items():
    for element in this_set:
        print(element)

def check_item(item : str) -> str:
    for element in this_set:
        if item == element:
            return "Item: {}, Found in the Set: {}".format(item,this_set)

        return "Item: {}, Not Found in The Set {}".format(item,this_set)

#Once the set is created, you cannot add new items;

def add_set_items(item : str) -> str:
    '''Fruit Name To Be Added?'''
    for element in item:
        if element.isdigit():
            return "Error: Can't Have Integer Value as a String"
    if not element.isalpha():
        return "Item Should Can Only Be String (str)\nYour Item: {}".format(item)
    this_set.add(item)
    return "Element is Added to the Set: {}\nYour Item: {}".format(this_set,item,type(item))


def main():
    print(access_set_items())
    print(check_item("Kiwi"))

    print(add_set_items("s[]"))

    str_val = "1"
    print(int(str_val))

if __name__ == "__main__":
    main()