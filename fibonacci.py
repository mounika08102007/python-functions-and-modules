def fibo(n):
    if n==0 or n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
a=int(input("Enter a number:"))
print("Fibonacci number:")
for i in range(a):
    print(fibo(i),end=" ")