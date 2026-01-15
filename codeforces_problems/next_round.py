converter = lambda x: int(x)
n_and_k =  list(map(converter ,input().split(" ")))
list_partc =  list(map(converter ,input().split(" ")))

count = 0
for i in range(n_and_k[0]):
    if  list_partc[i] > 0 and list_partc[i] >= list_partc[n_and_k[1]-1]:
        count += 1

print(count)

        

