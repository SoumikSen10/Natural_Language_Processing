
# Example 1 : Temperature Conversion
'''
def convert_temperature(temp,unit):
    """This function converts temperature between Celsius and Fahrenheit"""
    
    if unit == 'C':
        return temp * 9/5 + 32 # Convert Celsius to Fahrenheit 
    elif unit == 'F':
        return (temp - 32) * 5/9 # Convert Fahrenheit to Celsius
    else :
        return None
    
print(convert_temperature(25,'C'))
print(convert_temperature(77,'F'))    
'''

# Example 2 : Password Strength Checker

'''
def is_strong_password(password):
    """This function checks if the password is strong or not"""
    
    if len(password) < 8:
        return False
    
    if not any(char.isdigit() for char in password):
        return False
    
    if not any(char.islower() for char in password):
        return False

    if not any(char.isupper() for char in password):
        return False
    
    if not any(char in '!@#$%^&*()_+' for char in password):
        return False
    
    return True

# calling the function
print(is_strong_password("WeakPwd"))
print(is_strong_password("Str0ngPwd!"))

'''

# Example 3 : Calculate the Total Cost of Items in a Shopping Cart

'''
def calculate_total_cost(cart):
   total_cost = 0
   for item in cart :
       total_cost += item['price'] * item['quantity']
   return total_cost
   

# Example cart data
cart = [
    {'item': 'Apple', 'price': 0.5, 'quantity': 4},
    {'item': 'Banana', 'price': 0.3, 'quantity': 6},
    {'item': 'Orange', 'price': 0.7, 'quantity': 3}
] 

total_cost = calculate_total_cost(cart)
print(total_cost)

'''

# Example 4 : Check if a string is palindrome

'''
def is_palindrome(str):
    """This function checks if a string is palindrome or not"""
    str=str.lower().replace(" ","")
    return str==str[::-1]

print(is_palindrome("A man a plan a canal Panama"))    
print(is_palindrome("Hello"))
'''

# Example 5 : Calculate the factorial of a number using recursion

'''
def factorial(n):
    # This function calculates the factorial of a number using recursion
    
    if n==0 or n==1:
        return 1
    
    return n * factorial(n-1)

print(factorial(5))
'''

# Example 6 : Function to read a file and count frequency of each word
'''
def count_word_frequency(file_path):
    word_count={}
    with open(file_path,'r',encoding='utf-8') as file:
        for line in file:
            words = line.split()
            for word in words:
                word=word.lower().strip('.,!?;:"\'')
                word_count[word]=word_count.get(word,0)+1
    return word_count

filepath=r"Python_Revision\3-Functions\sample.txt"
word_frequency=count_word_frequency(filepath)
print(word_frequency)
'''

# Example 7 : Validate Email Address

import re

# Email validation function
def is_valid_email(email):
    """This function checks if the email is valid or not"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Calling the function
print(is_valid_email("test@example.com")) # Output : True

print(is_valid_email("invalid-email")) # Output : False