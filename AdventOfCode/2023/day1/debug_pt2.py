f = open("OUT.txt","r")
sum = 0

for line in f.readlines():
    try :
        num = int(line)
        sum += num
    except:
        print("Error in converting line : ",line)
            
print(sum)
