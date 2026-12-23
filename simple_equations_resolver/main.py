from calculate import *

def to_float(x):
    try:
        return float(x)
    except (ValueError, TypeError) as e:
        return x

def find_closing_parenthesis(text: str, start: int) -> int:
    depth = 0

    for i in range(start, len(text)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                return i
    return -1

def calculate(calcul: list) -> float:
    operator = {'+': add, '-': subtract, '*': multiply, '**': power, '/': divide, '//': fDivide, '%': modulo}
    res = float(calcul[0])
    symbole = ''
    for elem in calcul[1:]:
        if isinstance(elem, float):
            res = operator[symbole](res, elem)
            symbole = ''
        else:
            symbole = elem
    return res

def calculate_equation_x(equation :str, x :int) -> float:
    """Evaluate a mathematical equation for a given x value, handling nested 
    parentheses recursively. Multiplication and division must be enclosed in
    parentheses to ensure correct operator precedence."""
    equation = equation.replace('x', f" * {x}")
    a = equation.find('(')
    while a != -1:
        b = find_closing_parenthesis(equation, a)
        if b == -1:
            raise ValueError("Parenthesis is not closed")
        tmp = equation[a + 1:b]
        equation = equation[:a] + str(calculate_equation_x(tmp, x)) + equation[b + 1:]
        a = equation.find('(')
    equation = equation.split()
    equation = [to_float(i) for i in equation]
    i = 0
    size = len(equation)
    while i < size and size > 1:
        if equation[i] in ["*", "**", "/", "//", "%"]:
            equation[i] = calculate([equation[i - 1], equation[i], equation[i + 1]])
            equation.pop(i + 1), equation.pop(i - 1)
            size -= 2
            i -= 1
        i += 1
    return (calculate(equation))

if __name__ == "__main__":
    try:
        print(calculate_equation_x(input("Write an simple equation:\n"), input("Give the value of x:\n")))
    except ValueError as e:
        print(e)
    except:
        print("Error")
