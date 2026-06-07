# find how many times number repeats
def repeat(n):
    if n==0:
        return 0
    if n%10==5:
        return 1 +repeat(n//10)
    else :
        return repeat(n//10)
    

print(repeat(12345555553))
