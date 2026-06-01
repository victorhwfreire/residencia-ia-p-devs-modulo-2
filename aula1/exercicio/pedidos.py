"""Modulo de pedidos - versao legada para aula 1.

Este codigo eh propositalmente ruim: mal documentado, sem type hints,
funcoes grandes, nomes confusos, tratamento de erro generico.
O aluno deve usa-lo como input para o exercicio de prompt engineering.
"""


def calc(x, y):
    """calcula"""
    if x > 0 and y > 0:
        r = x * y
        if r > 1000:
            return r * 0.9
        return r
    else:
        return 0


def proc(d):
    """processa"""
    try:
        t = 0
        for i in d:
            t += calc(i["p"], i["q"])
        if t == 0:
            print("vazio")
        return {"t": t}
    except:
        return {"e": True}


def val(n, c):
    """valida"""
    if len(n) > 0:
        if c >= 0:
            return True
    return False


def add(a, b, c, d):
    """adiciona"""
    x = a
    if b is not None:
        x += b
    if c is not None:
        x += c
    if d is not None:
        x += d
    return x
