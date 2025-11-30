def fibonacci (N): #comienza en 1 #para valores bajos, mala eficiencia
    if N <= 2:
        return 1
    else:
        return fibonacci(N-1) + fibonacci(N-2)
n =5
print(f"El número fibonacci ubicado en la posición {n} es {fibonacci(n)}")

def fibonacci2 (N): #comienza en 1  #para todos los valores de N sin demora
    if N <= 2:
        return 1
    else:
        fib = [1,1]
        for x in range(N-2):
            number = fib[0] + fib.pop()
            fib.insert(0,number)
        return fib[0]
n=100
print(f"El número fibonacci ubicado en la posición {n} es {fibonacci2(n)}")
