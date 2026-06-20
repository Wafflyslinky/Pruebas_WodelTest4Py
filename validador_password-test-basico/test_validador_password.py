from validador_password import validar_password

def test_password_valido():
    assert validar_password("Password1!") == True

def test_password_muy_corto():
    assert validar_password("Ab1!") == False
