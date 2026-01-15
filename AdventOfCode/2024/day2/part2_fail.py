ord = 1
max = 0
prev_number = 0
oopsie= False
ASC = 1
DESC = 0
ord = ASC # 1 asc , 0 desc
gap_error = False


def safe_or_unsafe(L,max):
    global ord
    global prev_number
    global oopsie
    check_l = L[:2]
    print(check_l)

    if len(check_l) == 1:
        if oopsie :
            if (abs(prev_number-check_l[0]) > 3 or prev_number == check_l[0]) or(prev_number > check_l[0] and ord == ASC) or (prev_number < check_l[0] and ord == DESC) :
                print("prev_number : ",prev_number)
                print("checkl : ",check_l)
                return False
            else:
                return True

        
    
    if abs(check_l[0]-check_l[1]) > 3 or check_l[0] == check_l[1] :
        if len(L) == 2:
            if (abs(prev_number-check_l[0])>3 or check_l[0] == prev_number) and not oopsie:
                return False
            else:
                if (prev_number > check_l[0] and ord == ASC) or (prev_number < check_l[0] and ord == DESC) and not oopsie:
                    return False
                else:
                    return True


        if (abs(prev_number-check_l[1]) > 3 or prev_number == check_l[1]) and oopsie:
            print("prev_number : ",prev_number)
            print("gap : ",check_l[1]-prev_number)
            return False
           
        else:
            oopsie = True
            # prev_number = check_l[0]
            return safe_or_unsafe(L[1:],max)

    if len(L) == max:
        ord = ASC if check_l[0]<check_l[1] else DESC
        prev_number = check_l[0]
        return safe_or_unsafe(L[1:],max)

    if (check_l[0] > check_l[1] and ord == ASC) or (check_l[0] < check_l[1] and ord == DESC):
        if (prev_number > check_l[1] and ord == ASC) or (prev_number < check_l[1] and ord == DESC) and oopsie:
            print("prev_number : ",prev_number)
            print("check list :",check_l)
            print("ORDER : ",ord)
            return False 
        else:
            # print("made an ooopsie")
            oopsie = True
            prev_number = check_l[0]
            return safe_or_unsafe(L[1:],max)

    if len(L) == 2:
        return True
    elif len(L) <2:
        return True
    else:
        prev_number = check_l[0]
        return safe_or_unsafe(L[1:],max)

        

out = 0
with open("in.txt") as f:
    lines = f.readlines()
    for line in lines:
        max = len(line.split(" "))
        vals = list(map(int,line.split(" ")))
        print(vals)
        val = safe_or_unsafe(vals,len(vals))
        print("Val : ",val)
        print("Oopsier : ",oopsie)
        oopsie = False
        if val:
            out += 1

        # else:
        #     print("meh")


            

print(out)
        
