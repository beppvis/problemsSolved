ord = 1
max = 0
def safe_or_unsafe(L):
    check_L = L[:2]

    if abs(check_L[0]-check_L[1]) > 3 or not abs(check_L[0]-check_L[1]):
        return False 

    global ord # 1 -> Ascending ,0 -> Desc 
    
    if (check_L[1] > check_L[0] and ord )or (check_L[0] > check_L[1] and not ord):
        if len(L) == 2:
            return True

        else:
            return safe_or_unsafe(L[1:])
    elif len(L) == max:
        ord = 1 if check_L[1]>check_L[0] else 0
        return safe_or_unsafe(L)
    else:
        return False 

out = 0
with open("in.txt") as f:
    lines = f.readlines()
    for line in lines:
        max = len(line.split(" "))
        val = safe_or_unsafe(list(map(int,line.split(" "))))
        if val:
            out += 1

print(out)
        
