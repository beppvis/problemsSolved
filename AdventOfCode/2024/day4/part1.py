puzzle_copy =[]
next_word = {
    "X":"M",
    "M":"A",
    "A":"S",
    "S":"X",
}

def get_directions(puzzle,pos,
    directions = [[-1,-1],[0,-1],[1,-1],
        [-1,1],[0,1],[1,1]]) -> list:
    pos = list(pos)
    out = []

    char = puzzle[pos[1]][pos[0]]

    next = next_word[char]
    
    for direction in directions:
        if (pos[1] == 0  and direction[1] == -1) or (pos[0] == 0 and direction[0] == -1):
            print("Skipping ", direction, " for pos ",pos)
            continue 
        if (pos[1] == len(puzzle)-1  and direction[1] == 1) or (pos[0] == len(puzzle)-1 and direction[0] == 1):
            print("Skipping ", direction, " for pos ",pos)
            continue 
        directional_pos = pos.copy()
        directional_pos[0] += direction[0]
        directional_pos[1] += direction[1]
        print("directional_pos : ",directional_pos)
        directional_char = puzzle[directional_pos[1]][directional_pos[0]]
        if directional_char == next:
                out.append(direction)
    return out
            

def cascade(puzzle,position,direction) -> bool:
    print("CASCADE : ",direction)
    char = puzzle[position[1]][position[0]]
    next = next_word[char]
    position = list(position)
    print("CASCADE POSITION : ",position)
    if char == "S":
        desgin = "^"
        if puzzle_copy[position[1]][position[0]] in "W↗↖↘↙":
            desgin = "W"
        elif direction == [[1,-1]]:
            desgin = "↗"
        elif direction == [[-1,-1]]:
            desgin = "↖"
        elif direction == [[1,1]]:
            desgin = "↘"
        elif direction == [[0,1]]:
            desgin = "↙"
        else:
            print("design ubmbi ",direction)
        
        puzzle_copy[position[1]]=  puzzle_copy[position[1]][:position[0]] + desgin + puzzle_copy[position[1]][position[0]+1:] 

        return True
    if (position[1] == 0  and direction[1] == -1) or (position[0] == 0 and direction[0] == -1):
        print("Skipping ", direction, " for position ",position)
        return False
    if (position[1] == len(puzzle)-1  and direction[1] == 1) or (position[0] == len(puzzle)-1 and direction[0] == 1):
        print("Skipping ", direction, " for position ",position)
        return False

    position[0] += direction[0] 
    position[1] += direction[1] 

    dir_char= puzzle[position[1]][position[0]]

    print("dir char ",dir_char," char ",next)
    if dir_char == next:
        puzzle_copy[position[1]]=  puzzle_copy[position[1]][:position[0]] +"#"+ puzzle_copy[position[1]][position[0]+1:] 
        return cascade(puzzle,position,direction)
    else:
        puzzle_copy[position[1]]=  puzzle_copy[position[1]][:position[0]] +"."+ puzzle_copy[position[1]][position[0]+1:] 
        return False

def main_func(puzzle) -> int :
    out = 0 
    y = 0     
    for line in puzzle:
        if "XMAS" in line:
            out += line.count("XMAS")
        if "SAMX" in line:
            out += line.count("SAMX")

        x = 0
        for char in line:
            position = (x,y)
            if char == "X" :
                directions = get_directions(puzzle,position) 
                for direction in directions:
                    filled = cascade(puzzle,position,direction)
                    print("test")
                    print("Filled status : ",filled)
                    if filled:
                        out += 1
                else:
                    pass
            
                
            x += 1
        y += 1
    return out

with open("in.txt") as f:
    puzzle = f.readlines()
    puzzle_copy = puzzle.copy()
    out = main_func(puzzle)
    print("Out : ",out)

with open("out.txt","w") as out :
    out.writelines(puzzle_copy)


