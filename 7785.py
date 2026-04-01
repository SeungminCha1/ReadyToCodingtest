import sys
input = sys.stdin.readline

n = int(input())
people = set()
for _ in range(n):
    name, state = input().split()
    if state == "enter":
        people.add(name)
    elif state == "leave":
        people.remove(name)
people = sorted(people, key=str, reverse=True)
for i in people:
    print(i)