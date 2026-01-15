import json
f = open("input.txt","r")

debug_data = {}
def find_num(index:int,line:str,line_index:int):
    hit = False

    hit_index = index
    char = line[index]
    if char.isnumeric():
        hit = True

    if index > 0 and hit != True:
        char = line[index - 1]
        if char.isnumeric():
            hit = True
            hit_index = index - 1 

    if index < len(line) and hit != True:
        char = line[index + 1]
        if char.isnumeric():
            hit = True
            hit_index = index + 1

    search_index = hit_index
    out = ""# THE HIT CHAR 
    dir = 1
    if hit:
        while(search_index > 0 or search_index < len(line)):
            char = line[search_index]             
            if char.isnumeric():
                if dir == 1:
                    out = out+char
                elif dir == -1 and search_index != hit_index:
                    out = char + out
            elif dir == 1 and len(out) <= 1 :
                dir = -1
            else:
                break
            search_index = search_index + dir
        try:
            out = int(out)
        except:
            print("Oops cant convert out to int ")
        debug_data[line_index].append(out)
        return out
    else:
        return 0
                
               
lines = f.readlines()
line_index = 0
nums = []
for line in lines:
    debug_data[line_index] = []
    debug_data[line_index+1] = []
    i = 0
    for char in line:
        if not(char.isnumeric() or char == "." or char.isspace()):
            nums.append(find_num(i,line,line_index))
            if line_index > 0:
                nums.append(find_num(i,lines[line_index-1],line_index-1))
            if line_index < len(lines):
                nums.append(find_num(i,lines[line_index+1],line_index+1))
            # print(char,i)
        i += 1
    line_index += 1
print(sum(nums))

dbg_file = open("debug.txt","w")

json.dump(debug_data,dbg_file)
dbg_file.close()
f.close()

