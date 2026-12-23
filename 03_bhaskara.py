# Raízes reais da equação do segundo grau: ax² + bx + c = 0
from math import sqrt


def bhaskara(a, b, c):
    """Devolve uma tupla com as raízes reais (vazia se não houver)."""
    if a == 0:
        raise ValueError("O coeficiente 'a' não pode ser zero.")

    delta = b**2 - 4 * a * c

    if delta < 0:
        return ()
    if delta == 0:
        return (-b / (2 * a),)

    x1 = (-b + sqrt(delta)) / (2 * a)
    x2 = (-b - sqrt(delta)) / (2 * a)
    return (x1, x2)


if __name__ == "__main__":
    print("Equação: ax² + bx + c = 0")
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))

    if a == 0:
        print("Com a = 0 a equação não é do segundo grau.")
    else:
        raizes = bhaskara(a, b, c)
        if raizes:
            print("Raízes reais:", *raizes)
        else:
            print("A equação não tem raízes reais.")
