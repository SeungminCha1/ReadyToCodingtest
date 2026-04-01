# 형택아
import sys
input = sys.stdin.readline
n = int(input())
book_sold = {}
for _ in range(n):
    book = input().strip()
    if book not in book_sold:
        book_sold[book] = 1
    else:
        book_sold[book] += 1
book_sold = dict(sorted(book_sold.items(), key = lambda item: item[0]))
max_cnt = max(book_sold.values())
for key, v in book_sold.items():
    if v == max_cnt:
        print(key)
        break


# import sys
# input = sys.stdin.readline

# n = int(input())
# book_sold = {}

# for _ in range(n):
#     book = input().strip()
#     book_sold[book] = book_sold.get(book, 0) + 1

# result = sorted(book_sold.items(), key=lambda x: (-x[1], x[0]))
# print(result[0][0])