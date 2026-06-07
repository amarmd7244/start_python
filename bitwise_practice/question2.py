# print unique number from array
a=[1,2,3,3,2,1,5]
res=0
for num in a:
    res= res ^ num
print(res)