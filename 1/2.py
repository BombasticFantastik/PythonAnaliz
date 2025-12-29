i=int(input())
seasons=['winter','spring','summer','autumn']
if i>12 or i<1:
    print('NO')
else:    
    print(seasons[(i//3)%4])