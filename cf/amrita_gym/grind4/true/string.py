

string = input()


ele = 0
hmm = []
for i in range(1,len(string)):
    if string[i].islower() and string[i+1].islower() :
        ele +=1 
    else:
        hmm.append(ele)
        ele = 0

print(max(hmm))

        
