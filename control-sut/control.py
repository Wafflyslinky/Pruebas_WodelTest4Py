def contar_hasta_encontrar(lista, valor):
    pasos = 0
    for x in lista:
        pasos = pasos + 1
        if x == valor:
            break
    return pasos

def suma_pares(limite):
    total = 0
    i = 0
    while i < limite:
        i = i + 1
        if i % 2 != 0:
            continue
        total = total + i
    return total

