 = int(input())
l =[]

highest = ""
lowest = ""

for i in range(N):
    in_ = input()
    if len(in_) > len(highest):
        highest= in_
    l.append(in_)

no = False

L = sorted(l,key=len,reverse=True)
     
for word in L:
    if word not in highest:
        no = True
        break

if no:
    print("NO")
else:
    print("YES")
    next_printed = False
    for i in range(len(L)) :
        if next_printed:
            next_printed = False
            continue
        if i < len(L)-1:
            if L[i] not in L[i+1]:
                temp = L[i+1]
                L[i+1] = L[i]
                L[i] = temp
                next_printed = True

    for i in L:
        print(i)

