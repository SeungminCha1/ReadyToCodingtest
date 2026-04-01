import copy

n, m = map(int, input().split())
pann = []
for i in range(n):
  pann.append([])
  line1 = input()
  line1 = list(line1)
  pann[i] = copy.copy(line1)

cnt = 0
min_cnt = 64

for i in range(n):
  if i + 7 >= n:
    break
  for j in range(m):
    if j + 7 >= m:
        break
    start = pann[i][j]
    for first in ['B', 'W']:
        cnt = 0
        tmp = first
        for k in range(0, 8):
            if k % 2 == 0:
               tmp = first
            else :
               tmp = 'W' if first == 'B' else 'B'
            for c in range(0, 8):
                if tmp != pann[i + k][j + c]:
                    cnt += 1
                tmp = 'W' if tmp == 'B' else 'B'
        min_cnt = min(min_cnt, cnt)
        
print(min_cnt)