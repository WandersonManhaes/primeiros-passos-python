# Primeiros passos em Python

Quatro programas curtos, do mais simples ao mais avançado, a partir dos exercícios que fiz quando comecei a aprender Python.

| Arquivo | O que faz | O que se aprende |
|---|---|---|
| `01_ola_mundo.py` | Mostra uma mensagem na tela | `print()` |
| `02_entrada_de_dados.py` | Lê dados e monta uma frase | `input()`, `int()`, f-strings |
| `03_bhaskara.py` | Calcula as raízes reais de ax² + bx + c = 0 | funções, `if`, módulo `math` |
| `04_corpo_negro.py` | Integra a lei de Planck entre dois comprimentos de onda | NumPy, SciPy, integração numérica |

## Como executar

Os três primeiros precisam apenas do Python 3:

```
python 01_ola_mundo.py
```

O quarto usa bibliotecas externas:

```
pip install -r requirements.txt
python 04_corpo_negro.py
```
