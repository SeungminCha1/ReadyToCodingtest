n, m = map(int, input().split())
card = list(map(int, input().split()))
blkJck = 0
found = 0
for i in range(len(card) - 2):
    if found: break
    for j in range(i + 1, len(card) - 1):
        if found: break
        for k in range(j + 1, len(card)):
            s = card[i]+card[j]+card[k]
            if (s <= m) and (s > blkJck):
                blkJck = s
                if (s == m):
                    found = 1
                    break
print(blkJck)