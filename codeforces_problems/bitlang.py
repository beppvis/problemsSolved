N = int(input())
ram = 0
for i in range(1,N+1):
    command = input()  
    if "++" in command and "X" in command:
        ram += 1
    elif "--" in command and "X" in command:
        ram -= 1

print(ram)
