import sys
input = sys.stdin.readline

n = int(input())
for i in range(n):
    m = int(input())
    case = 1
    clothes_num = {}
    for _ in range(m):
        _, clothe_type = input().split()
        clothes_num[clothe_type] = clothes_num.get(clothe_type, 0) + 1

    for k, j in clothes_num.items():
        case *= j+1
    print(case - 1)
