import sys
input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))


# valid_k_list = []
# for k in range(1, n + 1):
#    is_k_valid = True
#    for i in range(n - k):
#        if a[i] > a[i+k]:
#            is_k_valid = False
#            break
#    if is_k_valid:
#        valid_k_list.append(k)
# print(*valid_k_list)


m_ = max(a)
for elem in a:
    print(m_ - elem, end=" ")
'''
20
21 13 34 1 21 7 36 24 44 31 19 46 42 45 35 21 46 16 43 45
'''
