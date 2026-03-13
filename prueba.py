import random
d = [[0 for _ in range(2)]for _ in range(10)]
n = len(d)
m = len(d[0])
for i in range(n):
    for j in range(m):
        d[i][j] = random.randint(1,10)

print(d)
sumax  = 0
sumay=0
for i in d:
    sumax += i[0]
    sumay += i[1]
print(sumax)
print(sumay)
