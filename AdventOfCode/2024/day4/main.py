
def main_func(puzzle):
    out = 0
    for y in range(1,len(puzzle)-1):
        for x in range(1,len(puzzle[y])-1):
            char = puzzle[y][x]
            if char == "A":
                print(y,x)
                print(puzzle[y-1][x-1]=="M")
                print(puzzle[y-1][x+1]=="M")
                print(puzzle[y+1][x-1]=="S")
                print(puzzle[y+1][x+1]=="S")

                if (puzzle[y-1][x-1] == "M" and puzzle[y-1][x+1] == "M") and (puzzle[y+1][x-1] == "S" and puzzle[y+1][x+1] == "S"):
                    print("me")
                    print("True")
                    out += 1
                elif (puzzle[y-1][x-1] == "S" and puzzle[y-1][x+1] == "S") and (puzzle[y+1][x-1] == "M" and puzzle[y+1][x+1] == "M"):
                    print("True")
                    out += 1
                elif (puzzle[y-1][x-1] == "M" and puzzle[y-1][x+1] == "S") and (puzzle[y+1][x-1] == "M" and puzzle[y+1][x+1] == "S"):
                    print("True")
                    out += 1
                elif (puzzle[y-1][x-1] == "S" and puzzle[y-1][x+1] == "M") and (puzzle[y+1][x-1] == "S" and puzzle[y+1][x+1] == "M"):
                    print("True")
                    out += 1
    return out

with open("in.txt") as f:
    puzzle = f.readlines()
    puzzle = list(map(lambda x: x.strip(),puzzle))
    out = main_func(puzzle)
    print("Out : ",out)



