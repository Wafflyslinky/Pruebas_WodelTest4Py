from bubble_sort import bubble_sort

def test_lista_vacia():
    assert bubble_sort([]) == []

def test_un_elemento():
    assert bubble_sort([5]) == [5]

def test_ya_ordenada():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_orden_inverso():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_con_repetidos():
    assert bubble_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

def test_con_negativos():
    assert bubble_sort([-3, 1, -1, 2, 0]) == [-3, -1, 0, 1, 2]

def test_dos_elementos_desordenados():
    assert bubble_sort([2, 1]) == [1, 2]
