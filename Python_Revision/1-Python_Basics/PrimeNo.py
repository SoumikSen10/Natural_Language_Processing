# Find prime numbers between 1 and 100.

def prime_check(n):
    for i in range(2,n):
        if n%i == 0 :
            return False
    return True # Only return True if no factors found

for num in range(1,101):
    if num > 1:
        if(prime_check(num)):
            print(num)
        else:
            continue
        



    
                