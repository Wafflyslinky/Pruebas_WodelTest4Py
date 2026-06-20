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
def x_busqueda_binaria__mutmut_orig(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_1(lista, objetivo):
    izquierda = None
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_2(lista, objetivo):
    izquierda = 1
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_3(lista, objetivo):
    izquierda = 0
    derecha = None
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_4(lista, objetivo):
    izquierda = 0
    derecha = len(lista) + 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_5(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 2
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_6(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda < derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_7(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = None
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_8(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) / 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_9(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda - derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_10(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 3
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_11(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] != objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_12(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] <= objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_13(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = None
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_14(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio - 1
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_15(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 2
        else:
            derecha = medio - 1
    return -1
def x_busqueda_binaria__mutmut_16(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = None
    return -1
def x_busqueda_binaria__mutmut_17(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio + 1
    return -1
def x_busqueda_binaria__mutmut_18(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 2
    return -1
def x_busqueda_binaria__mutmut_19(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return +1
def x_busqueda_binaria__mutmut_20(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -2

x_busqueda_binaria__mutmut_mutants : ClassVar[MutantDict] = {
'x_busqueda_binaria__mutmut_1': x_busqueda_binaria__mutmut_1, 
    'x_busqueda_binaria__mutmut_2': x_busqueda_binaria__mutmut_2, 
    'x_busqueda_binaria__mutmut_3': x_busqueda_binaria__mutmut_3, 
    'x_busqueda_binaria__mutmut_4': x_busqueda_binaria__mutmut_4, 
    'x_busqueda_binaria__mutmut_5': x_busqueda_binaria__mutmut_5, 
    'x_busqueda_binaria__mutmut_6': x_busqueda_binaria__mutmut_6, 
    'x_busqueda_binaria__mutmut_7': x_busqueda_binaria__mutmut_7, 
    'x_busqueda_binaria__mutmut_8': x_busqueda_binaria__mutmut_8, 
    'x_busqueda_binaria__mutmut_9': x_busqueda_binaria__mutmut_9, 
    'x_busqueda_binaria__mutmut_10': x_busqueda_binaria__mutmut_10, 
    'x_busqueda_binaria__mutmut_11': x_busqueda_binaria__mutmut_11, 
    'x_busqueda_binaria__mutmut_12': x_busqueda_binaria__mutmut_12, 
    'x_busqueda_binaria__mutmut_13': x_busqueda_binaria__mutmut_13, 
    'x_busqueda_binaria__mutmut_14': x_busqueda_binaria__mutmut_14, 
    'x_busqueda_binaria__mutmut_15': x_busqueda_binaria__mutmut_15, 
    'x_busqueda_binaria__mutmut_16': x_busqueda_binaria__mutmut_16, 
    'x_busqueda_binaria__mutmut_17': x_busqueda_binaria__mutmut_17, 
    'x_busqueda_binaria__mutmut_18': x_busqueda_binaria__mutmut_18, 
    'x_busqueda_binaria__mutmut_19': x_busqueda_binaria__mutmut_19, 
    'x_busqueda_binaria__mutmut_20': x_busqueda_binaria__mutmut_20
}

def busqueda_binaria(*args, **kwargs):
    result = _mutmut_trampoline(x_busqueda_binaria__mutmut_orig, x_busqueda_binaria__mutmut_mutants, args, kwargs)
    return result 

busqueda_binaria.__signature__ = _mutmut_signature(x_busqueda_binaria__mutmut_orig)
x_busqueda_binaria__mutmut_orig.__name__ = 'x_busqueda_binaria'
