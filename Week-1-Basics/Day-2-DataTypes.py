#DataTypes
#A data types tells us what type of value a variable is storing
#each type of data is stored differently and has different operations that can be performed on it
#like when we add two string values it concatenates them but when we add two integer values it performs arithmetic addition

#int - Integer data type stores whole numbers
x = 10
print(x)
print(type(x))

#float - Float data type stores decimal numbers
pi = 3.14
print(pi)
print(type(pi))

#str - String data type stores sequence of characters inside single or double quotes
name = "venu"
print(name)
print(type(name))

#bool -Boolean data type stores either True or False values
valid = True
print(valid)
print(type(valid))

#list - List data type stores multiple values in a single variable, values are ordered and changeable, allows duplicate values, defined using square brackets []
fruits = ["apple", "banana", "cherry", "apple"]
print(fruits)
print(type(fruits))

#tuple - Tuple data type stores multiple values in a single variable, values are ordered and unchangeable, allows duplicate values, defined using parentheses ()
colors = ("red", "green", "blue", "red")
print(colors)
print(type(colors))

#set - Set data type stores multiple values in a single variable, values are unordered and unindexed, does not allow duplicate values, defined using curly braces {}
numbers = {1, 2, 3, 1}
print(numbers)
print(type(numbers))

#dict - Dictionary data type stores data in key-value pairs, values are unordered, changeable, and do not allow duplicate keys, defined using curly braces {}
person = {"name": "venu", "age": 25, "city": "india"}
print(person)
print(type(person))
