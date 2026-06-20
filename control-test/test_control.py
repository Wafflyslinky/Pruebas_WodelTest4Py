from control import contar_hasta_encontrar, suma_pares

def test_contar_hasta_encontrar_primero():
    assert contar_hasta_encontrar([1, 2, 3], 1) == 1
    assert contar_hasta_encontrar([5, 1, 2], 5) == 1

def test_contar_hasta_encontrar_medio():
    assert contar_hasta_encontrar([1, 2, 3], 2) == 2
    assert contar_hasta_encontrar([4, 5, 6], 5) == 2

def test_contar_hasta_encontrar_ultimo():
    assert contar_hasta_encontrar([1, 2, 3], 3) == 3

def test_contar_hasta_encontrar_no_encontrado():
    assert contar_hasta_encontrar([1, 2, 3], 9) == 3

def test_suma_pares_basico():
    assert suma_pares(6) == 12
    assert suma_pares(4) == 6

def test_suma_pares_grande():
    assert suma_pares(10) == 30

def test_suma_pares_cero():
    assert suma_pares(0) == 0
    assert suma_pares(1) == 0
