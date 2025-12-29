money = int(input())
cnt=0
for i in range(0, money + 1, 10):
  for j in range(0, money - i + 1, 5): 
    cnt += (money - i - j) // 2 + 1
print(cnt) 