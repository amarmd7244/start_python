# count the even digits in number
def even(n):
    if n==0:
        return 0
    if (n%10)%2==0:
        return 1 + even(n//10)
    else:
        return even(n//10)
    
print(even(1234))