next_char = {
"X" : "M",
"M" : "A",
"A" : "S",
"S" : "X"
}

cross = []

def zapper(position,puz,directions=[(0,1),(1,1),(-1,1),(0,-1),(1,-1),(-1,-1),]):
    char = puz[position[1]][position[0]]
    out_directions = []
    for direction in directions:
        try:
            dir_x = position[0] + direction[0]
            dir_y = position[1] + direction[1]
            dir_position = (dir_x,dir_y)
            char = puz[position[1]][position[0]]
            need_char = next_char[char]
            check_char = puz[dir_y][dir_x]
            # print("char is : ",char)
            # # print("check _ char is : ",char)
            # print("need is : ",need_char)
            if check_char == need_char:
                print("position : ",dir_position) # print("Dir position : ",dir_position)
                cross[dir_y] = cross[dir_y][:dir_x]+"."+cross[dir_y][dir_x+1:]
                # print(check_char)
                out_directions.append((check_char,dir_position,direction))
        except:
            continue
    return out_directions



def test(pos,puz,direction=None):
    pos_dir = zapper(pos,puz)if direction == None else zapper(pos,puz,direction)
    # print(pos_dir)
    if len(pos_dir) == 0:
        return False
    for (char,position,dir) in pos_dir:
        if char == "S":
            return True
        else : 
            return test(position,puz,[dir])
               
        
def scan_line(line:str) -> int:    
    out = 0 

    if "XMAS" in line:
        out += line.count("XMAS")
    if "SAMX" in line:
        out += line.count("SAMX")

    return out

def parser(puz)->int:
    out = 0
    y = 0
    for line in puz:
        # out += scan_line(line)
        x = 0 
        for letter in line:
            if letter == "X":
                val = test((x,y),puz)
                if val : out+= 1
            x +=1
        y+=1
    return out
            

    


file = "in_test.txt"

if "test" in file:
    print("RUNNING IN TEST MODE")

with open(file) as f:
    puzzle = f.readlines()
    cross = puzzle
    out = 0 
    xmas_s = parser(puzzle)
    print(xmas_s)

with open("out.txt","w") as w:
    w.writelines(cross)

print(out)

#
