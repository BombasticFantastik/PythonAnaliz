inpt=input()

if '+' in inpt:
    inpt=inpt.split('+')
    print(int(inpt[0])+int(inpt[1]))
if '-' in inpt:
    inpt=inpt.split('-')
    print(int(inpt[0])-int(inpt[1]))
if '*' in inpt:
    inpt=inpt.split('*')
    print(int(inpt[0])*int(inpt[1]))