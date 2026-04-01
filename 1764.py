import sys
input = sys.stdin.readline
n, m = map(int, input().split())
not_listen = set()
not_watch = set()
for _ in range(n):
    not_listen.add(input().strip())

for _ in range(m):
    not_watch.add(input().strip())

not_listen_watch = not_listen & not_watch
not_listen_watch = sorted(not_listen_watch)
print(len(not_listen_watch))
for x in not_listen_watch:
    print(x)