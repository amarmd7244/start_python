# find sum of odd digits in number
def odd(n):
    if n==0:
        return 0
    if (n%10)%2!=0:
        return 1+odd(n//10)
    else:
        return odd(n//10)

print(odd(1234))
