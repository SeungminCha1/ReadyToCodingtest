min = 1667
n = int(input())
for i in range(0, n//5 + 1):
    for j in  range(0, n//3 + 1):
        if i*5 + j*3 == n:
            if (min > i + j):
                min = i + j
if min == 1667:
    min = -1
print(min)