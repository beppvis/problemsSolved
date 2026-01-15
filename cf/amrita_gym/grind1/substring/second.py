N = int(input())


l = []


highest = ""

for i in range(N):
    in_ = input()

    if len(in_) > len(highest):
        highest = in_
    l.append(in_)

no = False

for word in l:
    if word not in highest:
        no = True
        break
if no: 
    oruit



    print("YES")
    L = sorted(l,key=len)
    next_printed = False
    for i in range(len(L)) :
        if next_printed:
            next_printed = False
            continue
        if i < len(L)-1:
            if L[i] not in L[i+1]:
                temp = L[i+1]
                L[i+1] = L[i]
                L[i] = L[i+1]
                next_printed = True
        else:
            print(L[i])
