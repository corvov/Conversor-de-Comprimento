
# Online Python - IDE, Editor, Compiler, Interpreter
"""
def sum(a, b):
    return (a + b)

a = int(input('Enter 1st number: '))
b = int(input('Enter 2nd number: '))

print(f'Sum of {a} and {b} is {sum(a, b)}')
print(" ")

def test(*args):
    return sum(args)
    print(test(1, 2, 3, 4))
print(" ")

class calc:
    def add_even(self, n):
        return n if n % 2 == 0 else 0
c = calc()
s = 0
for i in range(1, 6):
    s += c.add_even(i)
print(s)

print(" ")
    
num = 5
a = [5, 10, 11, 13]
s = 0
for v in a:
    if v % num == 0:
        continue
    s += v
print(s)
print(" ")
"""
def f(n):
    if n == 0:
        return 1
    return n * f(n-1)
    print(n, type (n * f(n-1)))
    
count = 0
while count < 5:
    count += 1
    if count == 4:
        continue
    print(count, end = " ")