f = open("test.txt")
falses =[]
trues  = []
for line in f.readlines():
    if "False" in line:
        falses.append(line)
    if "True" in line:
        trues.append(line)


for line in falses:
    print(line)
for line in trues:
    print(line)
