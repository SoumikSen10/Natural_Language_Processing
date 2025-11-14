'''
def add(a,b):
    return a + b

result = add(3,5)
print(result)


# Default Arguments
def greet(name="Guest"):
    print(f"Hello {name} Welcome to the paradise")
    
greet()    

'''


# Variable Length Arguments

def print_numbers(*args):
    for number in args:
        print(number)
        
print_numbers(1,2,3,4,5,6,7,8,"Krish")        
  
  
# Keyword Arguments

def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}") 

print_details(name="Krish",age=32,country="India")               