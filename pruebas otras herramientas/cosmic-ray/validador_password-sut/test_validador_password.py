from validador_password import validar_password

def test_password_valido():
    assert validar_password("Password1!") == True

def test_password_exactamente_8():
    assert validar_password("Pass1!aB") == True

def test_password_muy_corto():
    assert validar_password("Ab1!") == False

def test_password_longitud_7():
    assert validar_password("Pass1!a") == False

def test_sin_mayuscula():
    assert validar_password("password1!") == False

def test_sin_minuscula():
    assert validar_password("PASSWORD1!") == False

def test_sin_digito():
    assert validar_password("Password!!") == False

def test_sin_especial():
    assert validar_password("Password12") == False
