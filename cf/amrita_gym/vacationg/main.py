

N = int(input())
days  = list(map(int,input().split()))

map_days = {
    0 : (0,0),
    1 : (0,1),
    2 : (1,0),
    3 : (1,1)
    
}

for day in days:
    
