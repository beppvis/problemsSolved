l, r = map(lambda x: int(x), input().split(" "))
lq = []
rq = []
pairs = []
for i in range(0, l+r):
    if (i < l):
        lq.append(i)
    else:
        rq.append(i)

flip = False
i = 0
while True:
    if not flip:
        val = lq.pop(0)
        rq.append(val)
    else:
        val = rq.pop(0)
        lq.append(val)
    if [lq, rq] in pairs:
        print(lq, rq)
        break
    else:
        pairs.append([lq, rq])
    i += 1
    flip = not flip
    print(flip)
print(i)
