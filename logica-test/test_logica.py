from logica import ambos_verdaderos, alguno_verdadero, mayor_y_positivo, menor_o_negativo

def test_ambos_verdaderos():
    assert ambos_verdaderos(True, True) == True
    assert ambos_verdaderos(True, False) == False
    assert ambos_verdaderos(False, True) == False
    assert ambos_verdaderos(False, False) == False

def test_alguno_verdadero():
    assert alguno_verdadero(True, False) == True
    assert alguno_verdadero(False, True) == True
    assert alguno_verdadero(False, False) == False
    assert alguno_verdadero(True, True) == True

def test_mayor_y_positivo():
    assert mayor_y_positivo(5, 3) == True
    assert mayor_y_positivo(-1, -3) == False
    assert mayor_y_positivo(3, 5) == False
    assert mayor_y_positivo(-5, 3) == False

def test_menor_o_negativo():
    assert menor_o_negativo(3, 5) == True 
    assert menor_o_negativo(-1, -2) == True
    assert menor_o_negativo(5, 5) == False
    assert menor_o_negativo(5, 3) == False
