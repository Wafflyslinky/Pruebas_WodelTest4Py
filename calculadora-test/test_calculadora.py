from calculadora import suma, resta, multiplicacion, division, modulo, potencia, division_entera

def test_suma():
    assert suma(3, 2) == 5
    assert suma(0, 0) == 0
    assert suma(-1, 1) == 0

def test_resta():
    assert resta(5, 3) == 2
    assert resta(0, 0) == 0
    assert resta(1, 3) == -2

def test_multiplicacion():
    assert multiplicacion(3, 4) == 12
    assert multiplicacion(0, 5) == 0
    assert multiplicacion(-2, 3) == -6

def test_division():
    assert division(10, 2) == 5.0
    assert division(7, 2) == 3.5
    assert division(-6, 3) == -2.0

def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(9, 3) == 0
    assert modulo(7, 4) == 3

def test_potencia():
    assert potencia(2, 3) == 8
    assert potencia(5, 0) == 1
    assert potencia(3, 2) == 9

def test_division_entera():
    assert division_entera(7, 2) == 3
    assert division_entera(9, 3) == 3
    assert division_entera(10, 4) == 2
