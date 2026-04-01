# # import heapq
import sys
input = sys.stdin.readline

# class Node:
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None
    
#     def insert(root, key):
#         if root is None:
#             return Node(key)
#         if key < root.key:
#             root.left = Node.insert(root.left,key)
#         else:
#             root.right = Node.insert(root.right, key)
#         return root

#     def search(root, key):
#         if root is None:
#             return False
#         if key < root.key:
#             return Node.search(root.left,key)
#         elif key == root.key:
#             return True
#         else: # key < root.key
#             return Node.search(root.right, key)
            


# n = int(input())
# a = list(map(int, input().split()))
# root = None
# for key in a:
#     root = Node.insert(root, key)

# m = int(input())
# b = list(map(int, input().split()))

# for i in b:
#     if Node.search(root, i):
#         print(1)
#     else:
#         print(0)

def Binary_search(st, en, med, key, a):
    if st > en:
        return False
    if a[med] == key:
        return True
    elif key < a[med]:
        return Binary_search(st, med - 1, (st + med - 1) // 2, key, a)
    else :
        return Binary_search(med + 1, en, (med + 1 + en) // 2, key, a)
    

n = int(input())
a = sorted(map(int, input().split()))
m = int(input())
b = map(int, input().split())

for key in b:
    if Binary_search(0, n - 1, (n - 1)// 2, key, a):
        print(1)
    else:
        print(0)