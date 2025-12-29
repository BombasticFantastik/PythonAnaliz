x,y=[float(i) for i in input().split()]

result=''
if y<=1:
    result+='1'
else:
    result+='0'
if y<=-x:
    result+='1'
else:
    result+='0'
if (((x**2) + (y**2))**0.5)<=1:
    result+='1'
else:
    result+='0'
if (((x-1)**2 + (y)**2)**0.5)<=1:
    result+='1'
else:
    result+='0'
print(result)


