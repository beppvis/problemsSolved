n,a,b,c = map(int,input().split(" "))

diff_type = set([a,b,c])
diff_lens = sorted(list(diff_type))

piecies = 0
if len(diff_lens) == 2:
    t_len = diff_lens[0] + diff_lens[1]
    if n%t_len == 0:
        next_cuts = int(n / (t_len)) 
        piecies = next_cuts* 2
    else:
        outs = []
        for i in diff_lens:
            if n % i == 0:
                outs.append(n//i)
        outs = sorted(outs,reverse=True)
        piecies = outs[0]

elif len(diff_lens) > 2:
    t_len = diff_lens[0] + diff_lens[1]
    next_cut = 0
    outs = []
    if n%t_len == 0:
        next_cut = n//t_len
        piecies = next_cut*2
    if n % (diff_lens[1] + diff_lens[2]) == 0: 
        next_cut = n//(diff_lens[1] + diff_lens[2])
        piecies = next_cut*2
    if n % (diff_lens[0] + diff_lens[2]) == 0: 
        next_cut = n//(diff_lens[0] + diff_lens[2])
        piecies = next_cut*2
    else:
        outs = []
        for i in diff_lens:
            if n%i ==0:
                outs.append(n//i)
        outs = sorted(outs,reverse=True)
        piecies = outs[0]

elif len(diff_lens) == 1:
    t_len = diff_lens[0]
    piecies = (n//t_len)
    
print(piecies)
