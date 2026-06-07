# print number n to 5 means 12345 ,take input =5
def x(n):
    if n==0:
        return
    print(n)
    x(n-1)
    
x(5)