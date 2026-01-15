

N = int(input())

out = []



for i in range(N):
    n = int(input())
    giving = list(map(int,input().split()))
    one = lambda x : 1
    plushies = list(map(one,range(n)))
    stable = False
    count = 0
    plushie_after = []

    plushie_after.append(plushies)

    while not stable:
        one = lambda x : 1 if x >= 1 else 0 
        plushies = list(map(one,plushies))

        if len(plushie_after)>=2:
            if plushies.count(1) == len(plushies):
                stable = True
                count  += 1
                break
            if plushies == plushie_after[-2]:
                stable = True
                count += 1
                break


        for giver in range(len(giving)):
            if plushies[giver] != 0: 
                to_index = giving[giver] -1
                plushies[to_index] += 1 
                plushies[giver] -= 1 
                plushie_after.append(plushies)
        count += 1

    out.append(count)

for i in out:
    print(i)
