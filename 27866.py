n = int(input())
min_decomp = 0
start = max(1, n - 9 * len(str(n)))
for i in range(start, n):
    sum_decomp = i + sum(map(int, str(i)))
    if (sum_decomp == n):
        min_decomp = i
        break

print(min_decomp)