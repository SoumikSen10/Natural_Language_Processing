
# The filter() function in python

# The filter() function constructs an iterator from elements of an iterable for which a function returns true. It is used to filter out items from a list (or any other iterable) based on a condition.


numbers = [1,2,3,4,5,6,7,8,9,10]

# using lambda function with filter to get even numbers
even_numbers = list(filter(lambda x : x%2 ==0, numbers))

# another way
def is_even(x):
    return x%2 == 0

even_numbers1 = list(filter(is_even,numbers))

print(even_numbers)
print(even_numbers1)


# check even and greater than 5

even_greater_5 = list(filter(lambda x : x%2 ==0 and x>5, numbers))
print(even_greater_5)



# filter() to check if age greater than 25 in dictionaries

people = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 22},
    {'name': 'Charlie', 'age': 25},
    {'name': 'David', 'age': 28}
]

def age_greater(person):
    return person['age']>25

adults1 = list(filter(age_greater,people))
print(adults1)

adults = list(filter(lambda person: person['age']>25,people))
print(adults)

# Conclusion
# The filter() function is a powerful tool for creating iterators that filter items out of an iterable based on a function. It is commonly used for data cleaning, filtering objects, and removing unwanted elements from lists. By mastering filter(), you can write more concise and efficient code for processing and manipulating collections in Python.