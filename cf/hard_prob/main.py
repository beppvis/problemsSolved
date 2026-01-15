N = int(input())


out = []

for i in range(N):

    m,a,b,c = map(int,input().strip().split())    

    x  =  m - a
    y = m - b  
    
    z = (x + y) - c

    if z >= 0:
        seated = a + b + c
    elif z < 0 :
        # if b+c <= m:
        if a+b < m*2:
            seated = a+b
        elif a+b >= m*2:
            seated = m*2
        # else:
        #     seated = m * 2

      
    out.append(seated)



for i in out:
    print(i)
