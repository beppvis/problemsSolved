

ppl = set()


n,k = map(int,input().split())

p=tuple(map(int,input().split()))

for p_ in p:
    ppl.add(p_)


if len(ppl) >= k:
    print("YES")
    x = 0
    for i in ppl:
        if x < k:
            print(p.index(i)+1,end = " ")
        else:
            break
        x+= 1
    print()
else:
    print("NO")
