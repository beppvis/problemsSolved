n = int(input())

total_nums=[]
start = 10 if n > 10 else 1 
for i in range(1,n):
    digits = str(i)
    digits = tuple(map(int,list(digits)))
    sum_digit  =  sum(digits)
    if i + sum_digit == n:
        total_nums.append(i)
        break

print(len(total_nums))
if len(total_nums) == 1: print(total_nums[0])
else:
    for i in total_nums:
        print(i)
