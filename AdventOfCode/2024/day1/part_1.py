l = []
r = []




def appender(tup):
    global l
    global r
    l.append(int(tup[0]))
    r.append(int(tup[1]))

with open("input.txt") as file:
    lines = file.readlines()
    for line in lines:
        m = line.split("   ")
        if len(m) == 2:
            appender(m)


l.sort()
r.sort()


sum = 0 

if len(l) == len(r):
    for i in range(len(l)):
        sum += abs(l[i]-r[i])
    print(sum)

else:
    print("Oopsie")
