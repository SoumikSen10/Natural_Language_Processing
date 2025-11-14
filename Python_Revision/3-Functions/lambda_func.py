# Lambda functions are small anonymous functions defined using the lambda keyword. They can have any number of arguments but only one expression. They are commonly used for short operations or as arguments to higher-order functions.


# Example 1:

# normal function
def addition(a,b):
    return a+b

addition(2,3)

#Syntax of lambda function:
addition = lambda a,b : a+b

print(type(addition))
print(addition(2,3))


# Example 2:

# normal function
def even1(num):
    if num%2==0:
        return True
    return False 


# Syntax of lambda function:
even = lambda num : True if num%2 == 0 else False
print(even(4))
print(even(5))


# map() with lambda function
numbers=[1,2,3,4,5,6]

# find square of each number
squared_numbers = list(map(lambda x : x**2, numbers))
print(squared_numbers) # Output: [1, 4, 9, 16, 25, 36]

