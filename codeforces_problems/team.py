N = int(input())


i_num = 0 
for i in range(1,N+1):
    filter = lambda x : int(x)
    in_list = list(map(filter,input().split(" ")))
    out  = sum(in_list)
    if out > 1:
        i_num += 1

print(i_num)
    
