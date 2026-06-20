from inspect import signature as _mutmut_signature
from typing import Annotated
from typing import Callable
from typing import ClassVar


MutantDict = Annotated[dict[str, Callable], "Mutant"]


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None):
    """Forward call to original or mutated function, depending on the environment"""
    import os
    mutant_under_test = os.environ['MUTANT_UNDER_TEST']
    if mutant_under_test == 'fail':
        from mutmut.__main__ import MutmutProgrammaticFailException
        raise MutmutProgrammaticFailException('Failed programmatically')      
    elif mutant_under_test == 'stats':
        from mutmut.__main__ import record_trampoline_hit
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__)
        result = orig(*call_args, **call_kwargs)
        return result
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_'
    if not mutant_under_test.startswith(prefix):
        result = orig(*call_args, **call_kwargs)
        return result
    mutant_name = mutant_under_test.rpartition('.')[-1]
    if self_arg:
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs)
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs)
    return result
def x_validar_password__mutmut_orig(password):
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
def x_validar_password__mutmut_1(password):
    n = None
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
def x_validar_password__mutmut_2(password):
    n = len(password)
    if n <= 8:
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
def x_validar_password__mutmut_3(password):
    n = len(password)
    if n < 9:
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
def x_validar_password__mutmut_4(password):
    n = len(password)
    if n < 8:
        return True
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
def x_validar_password__mutmut_5(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = None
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
def x_validar_password__mutmut_6(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = True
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
def x_validar_password__mutmut_7(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = None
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
def x_validar_password__mutmut_8(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = True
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
def x_validar_password__mutmut_9(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = None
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
def x_validar_password__mutmut_10(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = True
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
def x_validar_password__mutmut_11(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = None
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
def x_validar_password__mutmut_12(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = True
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
def x_validar_password__mutmut_13(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(None):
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
def x_validar_password__mutmut_14(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = None
        if c >= 'A' and c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_15(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'A' or c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_16(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c > 'A' and c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_17(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'XXAXX' and c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_18(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'a' and c <= 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_19(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'A' and c < 'Z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_20(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'A' and c <= 'XXZXX':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_21(password):
    n = len(password)
    if n < 8:
        return False
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_digito = False
    tiene_especial = False
    for i in range(n):
        c = password[i]
        if c >= 'A' and c <= 'z':
            tiene_mayuscula = True
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_22(password):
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
            tiene_mayuscula = None
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_23(password):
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
            tiene_mayuscula = False
        if c >= 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_24(password):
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
        if c >= 'a' or c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_25(password):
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
        if c > 'a' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_26(password):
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
        if c >= 'XXaXX' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_27(password):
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
        if c >= 'A' and c <= 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_28(password):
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
        if c >= 'a' and c < 'z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_29(password):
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
        if c >= 'a' and c <= 'XXzXX':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_30(password):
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
        if c >= 'a' and c <= 'Z':
            tiene_minuscula = True
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_31(password):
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
            tiene_minuscula = None
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_32(password):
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
            tiene_minuscula = False
        if c >= '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_33(password):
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
        if c >= '0' or c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_34(password):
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
        if c > '0' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_35(password):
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
        if c >= 'XX0XX' and c <= '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_36(password):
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
        if c >= '0' and c < '9':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_37(password):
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
        if c >= '0' and c <= 'XX9XX':
            tiene_digito = True
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_38(password):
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
            tiene_digito = None
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_39(password):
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
            tiene_digito = False
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_40(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' and c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_41(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' and c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_42(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' and c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_43(password):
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
        if c == '!' or c == '@' or c == '#' and c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_44(password):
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
        if c == '!' or c == '@' and c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_45(password):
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
        if c == '!' and c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_46(password):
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
        if c != '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_47(password):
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
        if c == 'XX!XX' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_48(password):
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
        if c == '!' or c != '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_49(password):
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
        if c == '!' or c == 'XX@XX' or c == '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_50(password):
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
        if c == '!' or c == '@' or c != '#' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_51(password):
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
        if c == '!' or c == '@' or c == 'XX#XX' or c == '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_52(password):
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
        if c == '!' or c == '@' or c == '#' or c != '$' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_53(password):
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
        if c == '!' or c == '@' or c == '#' or c == 'XX$XX' or c == '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_54(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c != '%' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_55(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == 'XX%XX' or c == '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_56(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c != '&' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_57(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == 'XX&XX' or c == '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_58(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c != '*':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_59(password):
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
        if c == '!' or c == '@' or c == '#' or c == '$' or c == '%' or c == '&' or c == 'XX*XX':
            tiene_especial = True
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_60(password):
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
            tiene_especial = None
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_61(password):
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
            tiene_especial = False
    return tiene_mayuscula and tiene_minuscula and tiene_digito and tiene_especial
def x_validar_password__mutmut_62(password):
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
    return tiene_mayuscula and tiene_minuscula and tiene_digito or tiene_especial
def x_validar_password__mutmut_63(password):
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
    return tiene_mayuscula and tiene_minuscula or tiene_digito and tiene_especial
def x_validar_password__mutmut_64(password):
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
    return tiene_mayuscula or tiene_minuscula and tiene_digito and tiene_especial

x_validar_password__mutmut_mutants : ClassVar[MutantDict] = {
'x_validar_password__mutmut_1': x_validar_password__mutmut_1, 
    'x_validar_password__mutmut_2': x_validar_password__mutmut_2, 
    'x_validar_password__mutmut_3': x_validar_password__mutmut_3, 
    'x_validar_password__mutmut_4': x_validar_password__mutmut_4, 
    'x_validar_password__mutmut_5': x_validar_password__mutmut_5, 
    'x_validar_password__mutmut_6': x_validar_password__mutmut_6, 
    'x_validar_password__mutmut_7': x_validar_password__mutmut_7, 
    'x_validar_password__mutmut_8': x_validar_password__mutmut_8, 
    'x_validar_password__mutmut_9': x_validar_password__mutmut_9, 
    'x_validar_password__mutmut_10': x_validar_password__mutmut_10, 
    'x_validar_password__mutmut_11': x_validar_password__mutmut_11, 
    'x_validar_password__mutmut_12': x_validar_password__mutmut_12, 
    'x_validar_password__mutmut_13': x_validar_password__mutmut_13, 
    'x_validar_password__mutmut_14': x_validar_password__mutmut_14, 
    'x_validar_password__mutmut_15': x_validar_password__mutmut_15, 
    'x_validar_password__mutmut_16': x_validar_password__mutmut_16, 
    'x_validar_password__mutmut_17': x_validar_password__mutmut_17, 
    'x_validar_password__mutmut_18': x_validar_password__mutmut_18, 
    'x_validar_password__mutmut_19': x_validar_password__mutmut_19, 
    'x_validar_password__mutmut_20': x_validar_password__mutmut_20, 
    'x_validar_password__mutmut_21': x_validar_password__mutmut_21, 
    'x_validar_password__mutmut_22': x_validar_password__mutmut_22, 
    'x_validar_password__mutmut_23': x_validar_password__mutmut_23, 
    'x_validar_password__mutmut_24': x_validar_password__mutmut_24, 
    'x_validar_password__mutmut_25': x_validar_password__mutmut_25, 
    'x_validar_password__mutmut_26': x_validar_password__mutmut_26, 
    'x_validar_password__mutmut_27': x_validar_password__mutmut_27, 
    'x_validar_password__mutmut_28': x_validar_password__mutmut_28, 
    'x_validar_password__mutmut_29': x_validar_password__mutmut_29, 
    'x_validar_password__mutmut_30': x_validar_password__mutmut_30, 
    'x_validar_password__mutmut_31': x_validar_password__mutmut_31, 
    'x_validar_password__mutmut_32': x_validar_password__mutmut_32, 
    'x_validar_password__mutmut_33': x_validar_password__mutmut_33, 
    'x_validar_password__mutmut_34': x_validar_password__mutmut_34, 
    'x_validar_password__mutmut_35': x_validar_password__mutmut_35, 
    'x_validar_password__mutmut_36': x_validar_password__mutmut_36, 
    'x_validar_password__mutmut_37': x_validar_password__mutmut_37, 
    'x_validar_password__mutmut_38': x_validar_password__mutmut_38, 
    'x_validar_password__mutmut_39': x_validar_password__mutmut_39, 
    'x_validar_password__mutmut_40': x_validar_password__mutmut_40, 
    'x_validar_password__mutmut_41': x_validar_password__mutmut_41, 
    'x_validar_password__mutmut_42': x_validar_password__mutmut_42, 
    'x_validar_password__mutmut_43': x_validar_password__mutmut_43, 
    'x_validar_password__mutmut_44': x_validar_password__mutmut_44, 
    'x_validar_password__mutmut_45': x_validar_password__mutmut_45, 
    'x_validar_password__mutmut_46': x_validar_password__mutmut_46, 
    'x_validar_password__mutmut_47': x_validar_password__mutmut_47, 
    'x_validar_password__mutmut_48': x_validar_password__mutmut_48, 
    'x_validar_password__mutmut_49': x_validar_password__mutmut_49, 
    'x_validar_password__mutmut_50': x_validar_password__mutmut_50, 
    'x_validar_password__mutmut_51': x_validar_password__mutmut_51, 
    'x_validar_password__mutmut_52': x_validar_password__mutmut_52, 
    'x_validar_password__mutmut_53': x_validar_password__mutmut_53, 
    'x_validar_password__mutmut_54': x_validar_password__mutmut_54, 
    'x_validar_password__mutmut_55': x_validar_password__mutmut_55, 
    'x_validar_password__mutmut_56': x_validar_password__mutmut_56, 
    'x_validar_password__mutmut_57': x_validar_password__mutmut_57, 
    'x_validar_password__mutmut_58': x_validar_password__mutmut_58, 
    'x_validar_password__mutmut_59': x_validar_password__mutmut_59, 
    'x_validar_password__mutmut_60': x_validar_password__mutmut_60, 
    'x_validar_password__mutmut_61': x_validar_password__mutmut_61, 
    'x_validar_password__mutmut_62': x_validar_password__mutmut_62, 
    'x_validar_password__mutmut_63': x_validar_password__mutmut_63, 
    'x_validar_password__mutmut_64': x_validar_password__mutmut_64
}

def validar_password(*args, **kwargs):
    result = _mutmut_trampoline(x_validar_password__mutmut_orig, x_validar_password__mutmut_mutants, args, kwargs)
    return result 

validar_password.__signature__ = _mutmut_signature(x_validar_password__mutmut_orig)
x_validar_password__mutmut_orig.__name__ = 'x_validar_password'
