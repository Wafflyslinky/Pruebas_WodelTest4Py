def validar_password(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'A' and c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
