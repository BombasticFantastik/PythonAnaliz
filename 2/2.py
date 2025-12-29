ln=int(input())
a=[int(i) for i in input().split()]

print(*a[0:ln//2][::-1],*a[ln//2:][::-1])