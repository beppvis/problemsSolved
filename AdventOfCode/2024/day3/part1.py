mul = "mul("


def cal(x:str,y:int) -> int:
    index = x.find("mul")
    num_part = x[index+4:] 
    try:
        x = int(num_part)
        return x*y
    except:
        return 0 


def solve(S:str):
    out = 0
    para_div = S.split(")")


    for part in para_div:

        test2 = part.split(",")
        if "mul(" in test2[0] :
            try:
                y = int(test2[1])
                mul = cal(test2[0],y)
                
                print("MUL val : ",mul)
                out += mul
            except :
                pass            
    return out


def find_x(S:str,mul_index:int) -> int:

    search_string = S[mul_index+4:]
    comma_index = search_string.find(",")
    x = search_string[:comma_index]

    # comma after mul( 
    if comma_index == -1:

        return 0  

    try:
        x = int(x)
        return x
    except:
        return 0

def find_y(S:str,mul_index:int) -> int:
    # remove till mul(
    search_string = S[mul_index+4:]
    comma_index = search_string.find(",")
    paranthesis_index = search_string.find(")")

    y = search_string[comma_index + 1:paranthesis_index]

    try:
        y = int(y)
        return y
    except:
        return 0

    

def find_mul(S:str):
    no_of_muls = S.count(mul)
    out = 0
    for i in range(no_of_muls):
        print(S)
        index = S.find(mul)
        print("index : ",index)
        #JUSt in case
        if index == -1: print("Mul Not Found")
        x = find_x(S,index)
        y = find_y(S,index)
        if x == 0 or y == 0 :
            S = S[index+4:]
            continue
        print(x,y)
        out += x*y
        S = S[index+4:]
    return out
   

file = "in.txt"

with open(file) as f:
    lines = f.readlines()
    fin = 0
    for line in lines:
        line = line[:len(line)-1]
        print(line)
        fin += find_mul(line)
    print(fin)
