# write program for number 5 to n

def recur(n):
    if n==0 :
        return
    # print(n)
    recur(n-1)
    print(n)
   
recur(5)