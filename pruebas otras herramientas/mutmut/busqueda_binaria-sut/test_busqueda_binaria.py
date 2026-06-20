from busqueda_binaria import busqueda_binaria

def test_elemento_en_inicio():
    assert busqueda_binaria([1, 3, 5, 7, 9], 1) == 0

def test_elemento_en_medio():
    assert busqueda_binaria([1, 3, 5, 7, 9], 5) == 2

def test_elemento_al_final():
    assert busqueda_binaria([1, 3, 5, 7, 9], 9) == 4

def test_elemento_no_encontrado():
    assert busqueda_binaria([1, 3, 5, 7, 9], 6) == -1

def test_lista_un_elemento_encontrado():
    assert busqueda_binaria([7], 7) == 0

def test_lista_un_elemento_no_encontrado():
    assert busqueda_binaria([7], 3) == -1

def test_dos_elementos_primero():
    assert busqueda_binaria([3, 7], 3) == 0

def test_dos_elementos_segundo():
    assert busqueda_binaria([3, 7], 7) == 1
