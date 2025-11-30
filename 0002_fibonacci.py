def fibonacci (N): #comienza en 1 #para valores bajos, mala eficiencia
    if N <= 2:
        return 1
    else:
        return fibonacci(N-1) + fibonacci(N-2)
n =10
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

def fibonacci3(N): #comienza en 1
    if N<=2:
        return 1
    else:
        num1 = 1
        num2 = 1
        for x in range(N-2):
            num = num1 + num2
            num2 = num1
            num1 = num
        return num
n=150
print(f"El número fibonacci ubicado en la posición {n} es {fibonacci3(n)}")

