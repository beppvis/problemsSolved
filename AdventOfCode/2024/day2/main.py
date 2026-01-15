ord = 1
max = 0
prev_number = 0
oopsie= False
ASC = 1
DESC = 0
gap_error = False


def set_ord(pair)->int:
    if pair[0] > pair[1]:
        return DESC
    elif pair[0] < pair[1]:
        return ASC
    else:
        return -1

def check_ord(pair,ord)->bool:
    if pair[0] > pair[1] and ord == DESC:
        return True
    elif pair[0] < pair[1] and ord == ASC:
        return True
    elif pair[0] == pair[1]:
        return False
    else:
        return False

def check_gap(pair)->bool:
    if abs(pair[0]-pair[1])<=3 and pair[0] != pair[1]:
        return True
    else:
        return False
    

def safe_or_unsafe(L,skipped)->(bool,str):
    ord = ASC
    max = len(L)
    ord = set_ord((L[0],L[1]))
    if ord == -1:
        if skipped:
            
            return False,"FIRST TWO EQUAL"
        skipped = True
        sub_set = L[1:]
        if safe_or_unsafe(sub_set,skipped)[0] == False:
            sub_set_r = L[0:1]+L[2:]
            # print("defactor : ",sub_set_r)
            return safe_or_unsafe(sub_set_r,skipped)
        else:
            return safe_or_unsafe(sub_set,skipped)
        return safe_or_unsafe(sub_set,skipped)

    for base_index in range(max-1):
        pair = (L[base_index],L[base_index + 1])


        if not check_ord(pair,ord):  
            # print("pair : ",pair)
            # print("ORDER error")
            if not skipped:
                skipped = True
                sub_set = L.copy()
                sub_set.pop(base_index+1)
                # print(sub_set)
                # print("test out :",safe_or_unsafe(sub_set,skipped))
                if safe_or_unsafe(sub_set,skipped)[0] == False:
                    sub_set_r = L.copy()
                    sub_set_r.pop(base_index)
                    # print("defactor : ",sub_set_r)
                    return safe_or_unsafe(sub_set_r,skipped)
                else:
                    return safe_or_unsafe(sub_set,skipped)
            return False,"ORDER ERROR"

        if not check_gap(pair):
            # print(pair)
            # print("GAP error")
            if not skipped:
                skipped = True
                sub_set = L.copy()
                sub_set.pop(base_index+1)
                sub_set_r = L.copy()
                sub_set_r.pop(base_index)
                if safe_or_unsafe(sub_set,skipped)[0] == False:
                    sub_set_r = L.copy()
                    sub_set_r.pop(base_index)
                    # print("defactor : ",sub_set_r)
                    return safe_or_unsafe(sub_set_r,skipped)
                else:
                    return safe_or_unsafe(sub_set,skipped)
                # print(sub_set)
            return False,"GAP ERROR"

    return True,"OKAY"
        
        


out = 0
# print("RUNNING IN TEST MODE")
with open("in.txt") as f:
    lines = f.readlines()
    for line in lines:
        # print()
        # print("Start")
        max = len(line.split(" "))
        vals = list(map(int,line.split(" ")))
        # print(vals)
        val,reason = safe_or_unsafe(vals,False)
        if not val and not("ORDER" in reason or "GAP" in reason):
            print(val,vals,reason)
        if val:
            out += 1

        # else:
        #     print("meh")


            

print(out)
        
