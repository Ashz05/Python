
## Tuple Items

Tuple items are ordered, unchangeable, and allow duplicate values.

Tuple items are indexed, the first item has index `[0]`, the second item has index `[1]` etc.

---

## Ordered

When we say that tuples are ordered, it means that the items have a defined order, and that order will not change.

---

## Unchangeable

Tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.

---

## Allow Duplicates

Since tuples are indexed, they can have items with the same value:

### Example

Tuples allow duplicate values:

```Python
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)
```

## Tuple Methods

Python has two built-in methods that you can use on tuples.

| Method                                                         | Description                                                                             |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [count()](https://www.w3schools.com/python/ref_tuple_count.asp) | Returns the number of times a specified value occurs in a tuple                         |
| [index()](https://www.w3schools.com/python/ref_tuple_index.asp) | Searches the tuple for a specified value and returns the position of where it was found |
