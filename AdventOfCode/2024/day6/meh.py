up = 1
down = 2
left = 3
right = 4

def find_objects(map)->(list,list):
    player = "^"
    obstacle = "#"
    obstacles_pos = []
    player_pos = []

    for y in range(len(map)):
        for x in range(len(map[y])):
            char = map[y][x]
            if char == player:
                player_pos = [x,y]
            if char == obstacle:
                obstacles_pos.append([x,y])
    return obstacles_pos,player_pos
    

def will_collide(obstacles_pos:list , pos:list, direction:int):
    global up,down,left,right
    next_pos = pos.copy()
    if direction == up:
        next_pos[1] += 1
    elif direction == down:
        next_pos[1] -= 1
    elif direction == left:
        next_pos[0] -= 1
    elif direction == right:
        next_pos[0] += 1
    if next_pos in obstacles_pos:
        return True
    else:
        return False



def update_player_pos(player_pos,direction):
    global map_debug
    if direction == up:
        player_pos[1] += 1
    elif direction == down:
        player_pos[1] -= 1
    elif direction == left:
        player_pos[0] -= 1
    elif direction == right:
        player_pos[0] += 1
    # map_debug[player_pos[1]] = map_debug[player_pos[1]][:player_pos[0]]+"#"+ map_debug[player_pos[1]][player_pos[0]+1:]


    
direction = up 
steps = 0
def walk(player_pos,obstacles_pos)->int:
    global direction
    global steps
    print(player_pos)
    if player_pos[0] == -1 or player_pos[0] == len(map[0]) or player_pos[1] == -1 or player_pos[1] == len(player_pos): 
        return steps
    collision = will_collide(obstacles_pos,player_pos,direction)               
    print("collishuioin ",collision)
    if collision:
        if direction == up:
            direction = right
        elif direction == down:
            direction = left
        elif direction == left:
            direction = up
        elif direction == right:
            direction = down
        print(direction)
        update_player_pos(player_pos,direction)
        steps += 1
        return walk(player_pos,obstacles_pos)
    else:
        update_player_pos(player_pos,direction)
        steps += 1
        return walk(player_pos,obstacles_pos)



f = open("in.txt")
f2 = open("out.txt","w")

right=1
left=3
up=3
down=4

map = f.readlines()
map_debug = map.copy()
obstacles_pos,player_pos = find_objects(map)
print("obstacle pos",obstacles_pos)
steps = walk(player_pos,obstacles_pos)
print("steps : ",steps)
f2.writelines(map_debug)
