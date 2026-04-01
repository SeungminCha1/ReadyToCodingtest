import sys
input = sys.stdin.readline

n = int(input())

integerList = {}
for _ in range(n):
    k = int(input())
    integerList[k] = integerList.get(k, 0) + 1

integerList = sorted(integerList.items(), key=lambda x : (x[1], -x[0]), reverse=True)
print(integerList[0][0])

max_cnt = 0 # 이렇게 비교하는게 더 빠름
answer = 0

for num, cnt in integerList.items():
    if cnt > max_cnt:
        max_cnt = cnt
        answer = num
    elif cnt == max_cnt:
        answer = min(answer, num)

print(answer)