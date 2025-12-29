a=[int(i) for i in input().split() if int(i)%2!=0]
a.sort()
if len(a)==0:
    a.append(0)
print(a[0])