mul = "mul("
dont = "don't()"
do = "do()"



def get_max_index(SearchString:str,objective:str)->int:
    objective_s = SearchString.count(objective)
    max_i = -1
    for i in range(objective_s):
        objective_index = SearchString.find(objective)
        real_objective_index = objective_index


        if objective_index == -1:
            return max_i

        real_objective_index += 7*i # since I deleted the before objective

        if real_objective_index > max_i:
            max_i = real_objective_index
        SearchString = SearchString[:objective_index]+SearchString[objective_index+7:]
    return max_i
        


def check_donts(S:str,mul_index:int)->bool:
    search_string = S[:mul_index]    
    print("Search String: ",search_string)
    if dont in search_string:
        dont_i = get_max_index(search_string,dont)
        do_i = get_max_index(search_string,do)
        print("dont_i:",dont_i)
        print("do_i:",do_i)
        # do  dont
        if dont_i > do_i:
            return True
        elif dont_i < do_i:
            return False
        else:
            print("OOpse")
            return False


    else:
        return False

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

    

def find_mul(S:str,freezed:bool):
    no_of_muls = S.count(mul)
    out = 0
    for i in range(no_of_muls):
        index = S.find(mul)

        if check_donts(S,index):
            S = S[:index]+S[index+4:]
            continue

        else:
            print("No donts : " ,S[:index + 4])
            pass

        # print("index : ",index)
        #JUSt in case
        if index == -1: print("Mul Not Found")
        x = find_x(S,index)
        y = find_y(S,index)
        if x == 0 or y == 0 :
            S = S[:index]+S[index+4:]
            continue
        print(x,y)
        out += x*y
        S = S[:index]+S[index+4:]
    return out
   

file = "in.txt"


if "test" in file:
    print("TEST MODE")

with open(file) as f:
    # lines = f.readlines()
    fin = 0
    freezed = False
    out = find_mul(f.read(),freezed)
    # print(out)
    # for line in lines:
    #     line = line[:len(line)-1]
    #     fin += find_mul(line,freezed)
    print(out)
