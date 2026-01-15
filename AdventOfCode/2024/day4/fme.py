puzzle_copy =[]
used = {}

next_word_dict = {
    "M":"A",
    "A":"S",
}
rev_next_word = {
    "S":"A",
    "A":"M"
}

next_word = next_word_dict

def get_directions(puzzle,pos,dictionary,
    directions = [[-1,-1],[1,-1],
        [-1,1],[1,1]]) -> list:
    pos = list(pos)
    out = []

    char = puzzle[pos[1]][pos[0]]

    next = dictionary[char]
    
    print("position : ",pos)
    for direction in directions:
        if (pos[1] == 0  and direction[1] == -1) or (pos[0] == 0 and direction[0] == -1):
            print("Skipping ", direction, " for pos ",pos, "X axis")
            continue 
        print(len(puzzle))
        if (pos[1] ==  len(puzzle)-1  and direction[1] == 1) or (pos[0] == len(puzzle[pos[1]])-1 and direction[0] == 1):
            print("Skipping ", direction, " for pos ",pos,"Y axis ")
            continue 
        directional_pos = pos.copy()
        directional_pos[0] += direction[0]
        directional_pos[1] += direction[1]
        print("directional_pos : ",directional_pos)
        directional_char = puzzle[directional_pos[1]][directional_pos[0]]
        print("direction_char : ",directional_char)
        print("Line : ",puzzle[directional_pos[1]])
        if directional_char == next:
                out.append(direction)
    return out
            


def cascade(puzzle,position,direction,dictionary) -> bool:
    print("CASCADE : ",direction)
    print("dict : ",dictionary)
    char = puzzle[position[1]][position[0]]
    position = list(position)
    print("CASCADE POSITION : ",position)
    print("CASCADE TARGET : ",list(dictionary.keys())[-1])


    target = list(dictionary.values())[-1]

    if dictionary == next_word_dict:
        target = "S"
    else:
        target = "M"
    
    if char == target :

        desgin = "^"
        if puzzle_copy[position[1]][position[0]] in "W↗↖↘↙":
            desgin = "W"
        elif direction  == [1,-1]:
            desgin = "↗"
        elif direction == [-1,-1]:
            desgin = "↖"
        elif direction == [1,1]:
            desgin = "↘"
        elif direction == [1,-1]:
            desgin = "↙"
        else:
            print("design ubmbi ",direction)
        
        puzzle_copy[position[1]]=  puzzle_copy[position[1]][:position[0]] + desgin + puzzle_copy[position[1]][position[0]+1:] 


        return True
    elif (position[1] == 0  and direction[1] == -1) or (position[0] == 0 and direction[0] == -1):
        print("Skipping ", direction, " for position ",position)
        return False
    elif (position[1] == len(puzzle)-1  and direction[1] == 1) or (position[0] == len(puzzle[position[1]])-1 and direction[0] == 1):
        print("Skipping ", direction, " for position ",position)
        return False

    dir_pos = position.copy()
    next = dictionary[char]
    dir_pos[0] += direction[0] 
    dir_pos[1] += direction[1] 

    dir_char= puzzle[dir_pos[1]][dir_pos[0]]

    print("dir char ",dir_char," char ",next)
    if dir_char == next:
        puzzle_copy[dir_pos[1]]=  puzzle_copy[dir_pos[1]][:dir_pos[0]] +"#"+ puzzle_copy[dir_pos[1]][dir_pos[0]+1:] 
        return cascade(puzzle,dir_pos,direction,dictionary)
    else:
        puzzle_copy[dir_pos[1]]=  puzzle_copy[dir_pos[1]][:dir_pos[0]] +"."+ puzzle_copy[dir_pos[1]][dir_pos[0]+1:] 
        return False



def cross(puzzle, position,direction):
    position = list(position)
    char = puzzle[position[1]][position[0]]
    next_word = next_word_dict

    if char == "S":
        next_word = rev_next_word
    elif char == "M":
        next_word = next_word_dict

    first_fall = cascade(puzzle,position,direction,next_word)
    if first_fall:
        print("FIRST FALL SUCESS")
        next_pos = position.copy()
        print((len(puzzle[position[1]])-1))
        print(position[0])
        if next_pos[0]+2 < (len(puzzle[next_pos[1]])):
            next_pos[0] += 2
            dir_char = puzzle[next_pos[1]][next_pos[0]]

            if dir_char == "S":
                next_word = rev_next_word
            elif dir_char == "M":
                next_word = next_word_dict
            else:
                return False

            direction[0] *= -1
            print("BEFORE SECOND FALL ",next_word)
            second_fall = cascade(puzzle,next_pos,direction,next_word)
            if second_fall:
                #Finding A's position
                next_pos[0] += direction[0]
                next_pos[1] += direction[1]
                #removing A
                puzzle[next_pos[1]]=  puzzle[next_pos[1]][:next_pos[0]] + "*" + puzzle[next_pos[1]][next_pos[0]+1:] 
                return True
            else:
                print("SECOND FALL FAILED")
                return False
        else:
            print("SECOND FAIL DUE TO SIZE")
            return False

def main_func(puzzle) -> int :
    out = 0 
    y = 0     
    for line in puzzle:
        x = 0
        for char in line:
            position = (x,y)
            if char in "MS" :
                print("POSITION: ",position)
                print("Me : ",char)

                dic = next_word_dict
                if char == "S" : 
                    dic = rev_next_word
                else:
                    dic = next_word_dict

                print("CHAR : ",char, "DICT : ",dic)

                directions = get_directions(puzzle,position,dic)
                for direction in directions:
                    direction = list(direction)
                    opp_dir = direction.copy()
                    ye = cross(puzzle,position,direction)
                    print("YE : ",ye)
                    if ye :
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

with open("out2.txt","w") as out :
    out.writelines(puzzle)


