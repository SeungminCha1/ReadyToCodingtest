import sys
input = sys.stdin.readline

n, m = map(int, input().split())
word_to_remember = {}
for _ in range(n):
    word = input().strip()
    if len(word) < m:
        continue
    word_to_remember[word] = word_to_remember.get(word, 0) + 1

result = sorted(word_to_remember.items(), key= lambda x: (-x[1], -len(x[0]), x[0]))

for word, _ in result:
    print(word)