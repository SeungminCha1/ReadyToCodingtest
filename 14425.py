import sys
input = sys.stdin.readline
n, m = map(int, input().split())
cnt = 0
s = {input().strip() for _ in range(n)}
for _ in range(m):
    if input().strip() in s:
        cnt += 1
print(cnt)