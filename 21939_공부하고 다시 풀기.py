import sys
input = sys.stdin.readline

def change_min_max(database):
    min_lev = 101
    min_prob = 0
    max_lev = 0
    max_prob = 0
    for p, l in database.items():
        if (l < min_lev):
            min_lev = l
            min_prob = p
        if (l > max_lev):
            max_lev = l
            max_prob = p
    return min_lev, min_prob, max_lev, max_prob

n = int(input())
min_lev = 101
min_prob = 0
max_lev = 0
max_prob = 0
database = {}
for _ in range(n):
    p, l = map(int, input().split())
    database[p] = l

min_lev, min_prob, max_lev, max_prob = change_min_max(database)

m = int(input())
for _ in range(m):
    command = input().split()
    if command[0] == 'add':
        p = int(command[1])
        l = int(command[2])
        database[p] = l
        min_lev, min_prob, max_lev, max_prob = change_min_max(database)
    elif command[0] == 'recommend':
        if command[1] == '1':
            print(max_prob)
        elif command[1] == '-1':
            print(min_prob)
    elif command[0] == 'solved':
        database.pop(int(command[1]))
        min_lev, min_prob, max_lev, max_prob = change_min_max(database)
