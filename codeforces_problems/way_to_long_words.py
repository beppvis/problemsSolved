N = int(input())

words = []
for i in range(1,N+1):
    words.append(input())

for word in words :
    split=""
    word_len = len(word)
    if word_len > 10:
        split = word[1:word_len-1]
        print(word[0]+str(len(split))+word[-1])
    else:
        print(word)
