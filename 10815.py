import sys
input = sys.stdin.readline
n = int(input())

set_check = set(input().split())

m = int(input())

check = input().split()
for x in check:
    if x in set_check:
        print(1, end=' ')
    else:
        print(0, end=' ')