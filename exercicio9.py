#Exercício 9

def maior_numero(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


# Teste
print(maior_numero(10, 20, 15))  # Saída: 20