
# Online Python - IDE, Editor, Compiler, Interpreter

"""def sum(a, b):
    return (a + b)

a = int(input('Enter 1st number: '))
b = int(input('Enter 2nd number: '))

print(f'Sum of {a} and {b} is {sum(a, b)}')
print(" ")

class Word:
    def vowels(self, word):
        count = 0
        for ch in word:
            if ch.lower() in "aeiou":
                count += 1
        return count
w = Word()
print(w.vowels("Object"))
print("")

class Counter:
    x = 1
    def nxt():
        Counter.x*= 2
        return Counter.x
for _ in range(4):
    print(Counter.nxt(), end="")
print("")
"""
import copy
lista_velha = [[1, 2], [3, 4], [5, 6]]
nova_lista = copy.deepcopy(lista_velha)

lista_velha.append([7, 8])
lista_velha [1] [1] = 9
print(nova_lista, ": Esta é agora a nova lista")
print("")
print("Lista antiga :", lista_velha)    
