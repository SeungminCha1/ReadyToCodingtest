import sys
input = sys.stdin.readline
card = {}

n = int(input())
input1 = input().split()
for key in input1:
    if key in card:
        card[key] += 1
    else: card[key] = 1

m = int(input())
input2 = input().split()
for key in input2:
    if key in card:
        print(card[key], end = ' ')
    else:
        print(0, end = ' ')