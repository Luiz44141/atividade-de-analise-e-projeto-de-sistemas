#Exercício 7

contador = 0

for i in range(10):
    numero = int(input(f"Digite o {i+1}º número: "))

    if numero % 2 == 0:
        contador += 1

print("Quantidade de números pares:", contador)