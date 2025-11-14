
# map() function in python

#The map() function applies a given function to all items in an input list (or any iterable) and returns a map object (which is an iterator). This is particularly useful for transforming data in a list comprehensively.

numbers=[1,2,3,4,5,6,7,8]

squared_numbers = list(map(lambda x : x**2, numbers))
print(squared_numbers)


# map multiple iterables
numbers1=[1,2,3]
numbers2=[4,5,6]

summed_numbers = list(map(lambda x,y : x+y, numbers1,numbers2))
print(summed_numbers)

# use map() to convert list of strings to list of integers

string_numbers = ["1","2","3","4","5"]
print(type(string_numbers[0]))

integer_numbers = list(map(int, string_numbers))#Typecasting done
print(integer_numbers)
print(type(integer_numbers[0]))


# Applying inbuilt functions with map()
words = ['apple','banana','cherry']
upper_word = list(map(str.upper,words))
print(upper_word)


def get_name(person):
    return person['name']

# list of dictionaries application example with map()
people=[
    {'name':'Krish','age':32},
    {'name':'Jack','age':33},
]

list_of_names = list(map(get_name,people))
print(list_of_names)

# The map() function is a powerful tool for applying transformations to iterable data structures. It can be used with regular functions, lambda functions, and even multiple iterables, providing a versatile approach to data processing in Python. By understanding and utilizing map(), you can write more efficient and readable code.