# write factorial of numbers 
def fact(n):
    if n==0:
        return 1 
         
    return n*fact(n-1)        #n=5*fact(5-1)=5*fact(4) now n=4 than its repeats untill base condition satisfied
     
    
print(fact(5))