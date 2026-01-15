n = int(input())

nominations = [1,5,10,20,100]
nominations = nominations[::-1]


bills = 0
for nomination in nominations:
    factor = n // nomination
    if factor:
        bills += factor
        n -= nomination * factor

print(bills)






