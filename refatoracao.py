#Verificar se o usuário está ativo
#Aplicar diferentes cálculos com base na categoria do usuário
#Considerar valores e pontos acumulados
#Aplicar ajustes finais dependendo do resultado


def calcular_valor(ativo, valor, taxa, categoria, pontos):
    if not ativo:
        return 0

    resultado = 0

    if categoria == "A":
        if valor > 50:
            resultado = valor * taxa
        else:
            resultado = valor + taxa

    elif categoria == "B":
        if pontos > 100:
            resultado = valor * (taxa + 0.1)
        else:
            resultado = valor * taxa

    elif categoria == "C":
        if valor > 100 and pontos > 50:
            resultado = (valor * taxa) - 20
        else:
            resultado = valor

    else:
        resultado = valor

    if resultado > 500:
        resultado -= 30

    return resultado


# 🔽 TESTES

print("Teste 1:", calcular_valor(True, 60, 2, "A", 10))
# Esperado: 120

print("Teste 2:", calcular_valor(True, 40, 2, "A", 10))
# Esperado: 42

print("Teste 3:", calcular_valor(True, 100, 2, "B", 150))
# Esperado: 210

print("Teste 4:", calcular_valor(True, 120, 2, "C", 60))
# Esperado: 220

print("Teste 5:", calcular_valor(False, 100, 2, "A", 50))
# Esperado: 0

print("Teste 6:", calcular_valor(True, 300, 2, "A", 10))
# Esperado: 570 (600 - 30)