

f = open("input.txt","r")


def valueIsThere(line:str)->bool:
    has_value = False
    for i in ["one","two","three","four","five","six","seven","eight","nine"] :
        if i in line:
            has_value = True
    return has_value


def get_num_str_size(num : int)->int:
    ret = 0 
    if num in [1,2,6]:
        ret = 3
    elif num in [3,7,8]:
        ret = 5
    elif num in [4,5,9]:
        ret = 4
    return ret

def line_cut(line:str,num:int,index:int)->str:
    cut_size = get_num_str_size(num) 
    # threefourthree -> found 3 ==> fourthree
    line_size = len(line)
    r_val = 1
    if (index - 1 < 0 ):
        r_val = 0

    cut_line = line[:index+1]+" "*(cut_size-2)+line[index+cut_size-1:]

    return cut_line

def match_num(line:str,result:dict)->str:
    ret = -1
    pos = 1 
    index = 0
    for i in ["one","two","three","four","five","six","seven","eight","nine"] :
        index = line.find(i)
        if index == -1 :
            pass
        else:
            result[line_no].append((index,pos))
            line = line_cut(line,pos,index)
            ret = pos
        pos += 1
    return line

def find_str_nums(result:dict,line:str,line_no:int)->dict:
    dbg_line = line

    while valueIsThere(line):
        # first match
        line = match_num(line,result)
    print("\nLine IN : ",dbg_line,end = "")
    print("Line OUT : |",line,"|",end = "")
    print("result : ",result[line_no])
    return result


result = {}
line_no = 0

for line in f.readlines():
    string = ""
    pos = 0 
    result[line_no] = []
    for char in line:
        if char.isdigit():
            val = int(char)
            result[line_no].append((pos,val))
            line_size = len(line)
            line = line.replace(char," ")
        pos += 1

    str_result = find_str_nums(result,line,line_no)

    result.update(str_result)
    line_no += 1


sum = 0 
out_f = open("OUT.txt","a")
for (key,vals) in result.items():
    if len(vals) == 0:
        continue
    l = []
    max_val_pos = vals[0][0] #first index
    min_val_pos = vals[0][0] #first index
    max_index = 0
    min_index = 0
    index = 0
    for (val_index,val) in vals:
        if val_index > max_val_pos:
            max_val_pos = val_index
            max_index = index
        if val_index < min_val_pos:
            min_val_pos = val_index
            min_index = index
        index += 1
  
    num = vals[min_index][1]*10 + vals[max_index][1]
    out_f.write(str(num)+"\n")
    sum += num

print(sum)



