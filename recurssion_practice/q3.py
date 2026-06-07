# sum of first n numbers n=5
def x(n):
    if n==0:
     return 0
    
    return n+x(n-1)
    
    
    

print(x(5))