# Densidade de energia da radiação de um corpo negro (lei de Planck)
# entre dois comprimentos de onda, por integração numérica.
import numpy as np
from scipy.constants import c, h, k
from scipy.integrate import quad

T = 1500               # temperatura (K)
lambda_min = 4995e-10  # comprimento de onda inicial (m)
lambda_max = 5005e-10  # comprimento de onda final (m)

# A frequência é inversamente proporcional ao comprimento de onda:
# o maior comprimento de onda corresponde à menor frequência.
nu_min = c / lambda_max
nu_max = c / lambda_min


def densidade_espectral(nu):
    """Lei de Planck: densidade de energia por frequência, em J·s/m³."""
    return (8 * np.pi * h * nu**3 / c**3) / np.expm1(h * nu / (k * T))


resultado, erro = quad(densidade_espectral, nu_min, nu_max)

print(f"Densidade de energia na faixa: {resultado:.4e} J/m³")
