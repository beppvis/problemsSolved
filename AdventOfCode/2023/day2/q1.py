f = open("input.txt",'r')

def get_color(line,result):
    index = 0
    vals = line.split(" ")
    for char in vals:
        if char.isdigit():
            num = int(char)
            color = vals[index+1]
            if "r" in color:
                if num > result["r"]:  
                    result["r"] = int(char)
            if "g" in color:
                if num > result["g"]:  
                    result["g"] = int(char)
            if "b" in color:
                if num > result["b"]:  
                    result["b"] = int(char)
        index += 1
def get_data():
    result = {}
    for line in f.readlines():
        new_line = line.replace("Game"," ")
        new_line = new_line.replace("red","R")
        new_line = new_line.replace("green","G")
        new_line = new_line.replace("blue","B")
        new_line = new_line.strip()

        words = new_line.split()
        game_no = words[0]
        game_no = game_no.replace(":","")
        game_no = int(game_no)
        new_line = new_line.replace((str(game_no)+": "),"")
        result[game_no] = {"r":0,"g":0,"b":0}
        for rolls in new_line.split(";"):
            rolls = rolls.strip()
            for color in rolls.split(","):
                color = color.strip()
                color = color.lower()
                get_color(color,result[game_no])

                 
    return result


result = get_data()

condition_str = eval(input("Enter the condition(r,g,b) : "))
condition = []

for val in condition_str :
    condition.append(int(val))


sum_no = 0

for (key,value) in result.items():

    if value["r"] <= condition[0]: 
        if value["g"] <= condition[1]: 
            if value["b"] <= condition[2]: 
                sum_no += int(key)

print("Possible sum : ",sum_no)

