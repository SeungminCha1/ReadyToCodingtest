n = input()
n = list(n)

for i in range(0, len(n)):
    for j in range(i + 1, len(n)):
        if (int(n[i]) < int(n[j])):
            tmp = n[i]
            n[i] = n[j]
            n[j] = tmp

n = ''.join(n)
print(n)