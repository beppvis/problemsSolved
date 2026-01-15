
f = open("input.txt","r")

sum = 0
for in_s in f.readlines():
    pos = 0
    number = ""
    for char in in_s:
        try:
            num = int(char)
            number = number + char

        except:
            continue    

    try:
        if len(number) > 2:
            number = number[0]+number[-1]
        number = int(number)
        if number <=9:
            number += number*10 
        print("number : ",number)
        sum += number
    except:
        continue

print(sum)




