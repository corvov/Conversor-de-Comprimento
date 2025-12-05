
# Online Python - IDE, Editor, Compiler, Interpreter
# aproximação a raiz quadrada perfeita
"""def bissection_root_n(x, epsilon):
    num_guess = 0
    low = 0
    high = x
    guess = (high + low)/2.0
    while abs(guess**2 - x) >= epsilon:
        if guess**2 < x:
            low = guess
        else:
            high = guess
        guess = (high + low)/2.0
        num_guess += 1
    print("num_guess =", num_guess)
    print("")
    return guess
print(bissection_root_n(25, 0.01))
"""
x = [10, 20, 30]
#A primeira casa conta a posição a mostrar(1,..)
x.insert(0, 99)
print(x)


                