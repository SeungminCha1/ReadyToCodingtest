import sys
input = sys.stdin.readline

n, m = map(int, input().split())
waitingList = dict()

for i in range(m):
    num = input().strip()
    waitingList[num] = i
waitingList = sorted(waitingList.items(), key=lambda x: x[1])
for i in range(n):
    if i >= len(waitingList):
        break
    print(waitingList[i][0])