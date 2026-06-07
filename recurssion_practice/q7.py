# largest digit find n=1398573
def largedigit(n):
    if n==0:
        return 0
    a=n%10
    b=largedigit(n//10)
    return max(a,b)

print(largedigit(12345678))
    
