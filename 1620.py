import sys
input = sys.stdin.readline
n, m = map(int, input().split())
num_to_name = {}
name_to_num = {}

for i in range(1, n + 1):
    name = input().strip()
    num_to_name[i] = name
    name_to_num[name] = i

for _ in range(m):
    search = input().strip()
    if search.isdigit():
        print(num_to_name[int(search)])
    else :
        print(name_to_num[search])