


reflection={"p":"q","q":"p","w":"w"}

N = int(input())


out = []
for i in range(N):
    new_string = ""
    string = input()
    string = string[::-1]
    for char in string:
        new_string = new_string + reflection[char]
    out.append(new_string)

for i in out:
    print(i)


