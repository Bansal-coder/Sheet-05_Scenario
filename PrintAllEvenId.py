A= list(map(int, input ("Enter number separated by space: ").split()))
Even= [ ]
Odd= [ ]
for i in A:
    if i%2==0:
        Even.append (i)
    else:
        Odd.append (i) 
print (Even)

# # by sir 
# a = list(map(int, input().split()))
# e = []
# for i in range(n):
#    if a[i] % 2 == 0:
#        e.append(a[i])
# if len(e) == 0:
#    e.append(-1)
# print(e)