
# Online Python - IDE, Editor, Compiler, Interpreter
# aproximação a raiz quadrada perfeita
def bissection_root(x):
    epsilon = 0.001
    low = 0
    high = x
    guess = (high + low)/2.0
    while abs(guess**2 - x) >= epsilon:
        if guess**2 < x:
            low = guess
        else:
            high = guess
        guess = (high + low)/2.0
    return guess
print(bissection_root(2))
                