f = open("in_test.txt")

in_map = list(map(lambda x: x.strip(),f.readlines()))

print(in_map)


player_pos = []
obstacles = []

obstacle = "#"
player = "^"


for y in range(len(in_map)):
    for x in range(len(in_map[y])):
        char  = in_map[y][x]
        if char == player:
            player_pos = [x,y]
        if char == obstacle:
            obstacles.append([x,y])

print(player_pos)
print(obstacles)


left = [-1,0]
right = [1,0]
up = [0,-1]
down = [0,1]

player_inscreen = True

direction = up 

def check_collision(player_pos:list,obstacles:list,direction:list):
    next_pos = player_pos.copy()
    next_pos[0] += direction[0]
    next_pos[1] += direction[1]
    if next_pos in obstacles:
        return True
    else:
        return False

steps = 0
step_pos = set()
collishion_num = 0
while player_inscreen:
    print(player_pos)
    colliding = check_collision(player_pos,obstacles,direction)
    if colliding:
        collishion_num += 1
        if direction[1]:
            direction[0] = direction[1] * -1
            direction[1] = 0
        elif direction[0]:
            direction[1] = direction[0] 
            direction[0] = 0 
        print("direction ",direction)

    player_pos[0] += direction[0]
    player_pos[1] += direction[1]
    if -1 in player_pos or player_pos[0] == len(in_map[0]) or player_pos[1] == len(in_map):
        player_inscreen=False
    else:
        step_pos.add(tuple(player_pos))
print("steps : ",len(step_pos))
print("no of collisions : ",collishion_num)


    #     0,-1
    # -1,0   +1,0
    #     0,+1
    



