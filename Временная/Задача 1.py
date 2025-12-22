
def calculator(a, b, s):
    if s == '+':
        return a + b
    elif s == '-':
        return a - b
    elif s == '*':
        return a * b
    elif s == '/':
        return a / b

print(calculator(1, 2, '+'))
print(calculator(1, 2, '-'))
print(calculator(1, 2, '*'))
print(calculator(1, 2, '/'))

print(calculator(1, 2, '$'))
print(calculator(2, 0, '/'))