n= int(input())
a= list(map(int, input().split()))
c=[]
for i in a:
    if i%5==0:
        c.append(i)
c.reverse()
print(c)
