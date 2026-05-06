n = int(input("Type: "))
fib = []
fib.append(0)
fib.append(1)
for i in range(2,n):
    fib.append(fib[i-1]+fib[i-2])
    i=i+1
print(fib[n-1])