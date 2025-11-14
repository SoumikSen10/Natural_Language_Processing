
'''

list1 = ["Krish","Jack","Jacob",1,2,3,4,5]
print(list1)

# Another way to create a list
lst = list()
print(type(lst))

list2 = [1,"Hello",3.14,True]
print(list2)


# Accessing elements
fruits = ["apple","banana","cherry","kiwi","guava"]

for fruit in fruits:
    print(fruit)
    
print(fruits[4]) 
print(fruits[-1]) 

print(fruits[1:]) 
print(fruits[1:3]) 
print(fruits[-1:])

'''

#slicing
'''
numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[2:5])
print(numbers[:5])
print(numbers[5:])
print(numbers[::2])
print(numbers[::-1])

# Iterate with index
for index, number in enumerate(numbers):
    print(index,number)
    
'''

    
# List comprehension 

'''
#Example 1
#normal way   
list3=[]
for x in range(10):
    list3.append(x**2)

print(list3)    

#list comprehension way
list4 = [x**2 for x in range(10)]
print(list4)


#Example 2
#normal way   
list5=[]
for x in range(10):
    if x%2 == 0:
        list5.append(x)   

print(list5)    

#list comprehension way
list6 = [x for x in range(10) if x%2 == 0]
print(list6)


# Nested list comprehension

lst1=[1,2,3,4]
lst2=['a','b','c','d']

pair = [[i,j] for i in lst1 for j in lst2]
print(pair)

# List comprehension with function calls
words = ["hello","world","python","list","comprehension"]
lengths = [len(word) for word in words]
print(lengths) # Output: [5,5,6,4,13]

'''



'''

# Tuples

empty_tuple = ()
print(empty_tuple)
print(type(empty_tuple))

mixed_tuple = (1,"Hello",3.14,True)
print(mixed_tuple)

# Accessing elements
print(mixed_tuple[1])

# Not possible to modify tuple elements since tuples are immutable
mixed_tuple[1]="World"
print(mixed_tuple)

'''

# Packing and Unpacking Tuples

'''

packed_tuple = (1,"Hello",3.14)
print(packed_tuple)

a,b,c = packed_tuple
print(a)
print(b)
print(c)

#Unpacking with *

numbers = (1,2,3,4,5,6)
first,*middle,last = numbers
print(first)
print(middle)
print(last)

'''

#Nested Tuples

'''
tuple1 = ((1,2,3),("Hello","World"),(4,5,6))
print(tuple1)
print(tuple1[2][1])

# Example use of tuples is as dictionary keys which should be immutable

#Nested List
lst = [[1,2,3,4],[6,7,8,9],[1,"Hello",3.14,"c"]]
print(lst)
print(lst[1][2])
'''


# Dictionaries

'''
empty_dict = {}
print(type(empty_dict))

# another way to create dictionary

dict1 = dict()
print(type(dict1))
'''

'''
student = {"name":"Krish","age":32,"grade":'A'}
print(student)
print(type(student))

# Accessing elements
print(student["name"])
print(student["age"])


# Accessing using get() method
print(student.get("grade"))
print(student.get("last_name"))
print(student.get("last_name","Not Available"))

# Modifying dictionary elements
# Dictionaries are mutable, so you can add, update or delete elements

print(student)

student["age"] = 33 #updated value
print(student)
student["address"]="India" #added new key-value pair
print(student)

del student["grade"] #deleting key-value pair
print(student)

keys = student.keys()
print(keys)

values = student.values()
print(values)
'''

'''
student = {"name":"Krish","age":32,"grade":'A'}
items = student.items() #get all key-value pairs
print(items)


# shallow copy
student_copy = student.copy()
print(student)
print(student_copy)

student["name"]="Krish2" #modifying original dictionary
print(student)
print(student_copy) #copy remains unchanged


# Iterating over dictionaries
# You can use loops to iterate over dictionaries, keys, values, or items.

# Iterating over keys
for key in student.keys():
    print(key)
    
    
# Iterating over values
for value in student.values():
    print(value)
    
    
# Iterate over key-value pairs
for key, value in student.items():
    print(f"{key}:{value}")    
'''


'''
# Nested Dictionaries
students = {
    "student1":{
        "name":"Krish",
        "age":32
    },
    "student2":{
        "name":"Jack",
        "age":28
    }
}

print(students)
print(students["student1"]["name"])
print(students["student2"]["age"])


# Iterating over nested dictionaries
for student_id, student_info in students.items():
    print(f"{student_id}:{student_info}")
    for key,value in student_info.items():
        print(f" {key}:{value}")
'''

'''
# Dictionary Comprehension
squares = { x:x**2 for x in range(5)}
print(squares)


# Condition for dictionary comprehension
evens = {x:x**2 for x in range(10) if x%2==0}
print(evens)
'''



# Practical Examples

# Use a dictionary to count frequency of elements in list

numbers = [1,2,2,3,3,3,4,4,4,4]

frequency = {}

for number in numbers:
    if number in frequency:
        frequency[number]+=1
    else:
        frequency[number]=1

print(frequency)          



# Merge two  dictionaries into one

dict1 = {"a":1,"b":2}
dict2 = {"c":3,"d":4}

merged_dict = {**dict1,**dict2}
print(merged_dict)  




# Sets
empty_set = set()
print(type(empty_set))

# another way to create set
set1 = {1,2,3,4,5}
print(set1)

# Adding elements
empty_set.add(1)
empty_set.add(2)
empty_set.add(2) # duplicate, will be ignored
print(empty_set)

# Removing elements
empty_set.remove(1)
print(empty_set)

# Membership testing
print(2 in empty_set)
print(1 in empty_set)