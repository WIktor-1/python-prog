while 1:
    try:
        n = input('Please enter a positive integer\n\t:')
        if int(n) < 0: raise KeyError
        else: break
    except KeyError: pass
    
n = int(n)
i = 0
while i**2<=n:
    if i % 2 == 0:
        i = i**2
        print(i)
    i = i + 1
