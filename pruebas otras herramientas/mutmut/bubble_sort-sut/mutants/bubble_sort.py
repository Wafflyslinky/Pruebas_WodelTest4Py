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
def x_bubble_sort__mutmut_orig(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_1(lista):
    n = None
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_2(lista):
    n = len(lista)
    for i in range(None):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_3(lista):
    n = len(lista)
    for i in range(n + 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_4(lista):
    n = len(lista)
    for i in range(n - 2):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_5(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = None
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_6(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = True
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_7(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(None):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_8(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i + 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_9(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n + i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_10(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 2):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_11(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] >= lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_12(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j - 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_13(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 2]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_14(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = None
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_15(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j - 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_16(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 2] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_17(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j - 1], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_18(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 2], lista[j]
                swapped = True
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_19(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = None
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_20(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = False
        if not swapped:
            break
    return lista
def x_bubble_sort__mutmut_21(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if swapped:
            break
    return lista
def x_bubble_sort__mutmut_22(lista):
    n = len(lista)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                swapped = True
        if not swapped:
            return
    return lista

x_bubble_sort__mutmut_mutants : ClassVar[MutantDict] = {
'x_bubble_sort__mutmut_1': x_bubble_sort__mutmut_1, 
    'x_bubble_sort__mutmut_2': x_bubble_sort__mutmut_2, 
    'x_bubble_sort__mutmut_3': x_bubble_sort__mutmut_3, 
    'x_bubble_sort__mutmut_4': x_bubble_sort__mutmut_4, 
    'x_bubble_sort__mutmut_5': x_bubble_sort__mutmut_5, 
    'x_bubble_sort__mutmut_6': x_bubble_sort__mutmut_6, 
    'x_bubble_sort__mutmut_7': x_bubble_sort__mutmut_7, 
    'x_bubble_sort__mutmut_8': x_bubble_sort__mutmut_8, 
    'x_bubble_sort__mutmut_9': x_bubble_sort__mutmut_9, 
    'x_bubble_sort__mutmut_10': x_bubble_sort__mutmut_10, 
    'x_bubble_sort__mutmut_11': x_bubble_sort__mutmut_11, 
    'x_bubble_sort__mutmut_12': x_bubble_sort__mutmut_12, 
    'x_bubble_sort__mutmut_13': x_bubble_sort__mutmut_13, 
    'x_bubble_sort__mutmut_14': x_bubble_sort__mutmut_14, 
    'x_bubble_sort__mutmut_15': x_bubble_sort__mutmut_15, 
    'x_bubble_sort__mutmut_16': x_bubble_sort__mutmut_16, 
    'x_bubble_sort__mutmut_17': x_bubble_sort__mutmut_17, 
    'x_bubble_sort__mutmut_18': x_bubble_sort__mutmut_18, 
    'x_bubble_sort__mutmut_19': x_bubble_sort__mutmut_19, 
    'x_bubble_sort__mutmut_20': x_bubble_sort__mutmut_20, 
    'x_bubble_sort__mutmut_21': x_bubble_sort__mutmut_21, 
    'x_bubble_sort__mutmut_22': x_bubble_sort__mutmut_22
}

def bubble_sort(*args, **kwargs):
    result = _mutmut_trampoline(x_bubble_sort__mutmut_orig, x_bubble_sort__mutmut_mutants, args, kwargs)
    return result 

bubble_sort.__signature__ = _mutmut_signature(x_bubble_sort__mutmut_orig)
x_bubble_sort__mutmut_orig.__name__ = 'x_bubble_sort'
