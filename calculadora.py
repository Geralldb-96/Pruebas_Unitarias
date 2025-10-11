import math

def sumar(a, b): return a + b
def restar(a, b): return a - b
def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b

def seno(x): return math.sin(math.radians(x))
def coseno(x): return math.cos(math.radians(x))
def tangente(x): return math.tan(math.radians(x))
def arcseno(x): return math.degrees(math.asin(x))
def arccoseno(x): return math.degrees(math.acos(x))
def arctangente(x): return math.degrees(math.atan(x))
def log_base10(x):
    if x <= 0:
        raise ValueError("Log base 10 solo definido para x > 0")
    return math.log10(x)
def log_natural(x):
    if x <= 0:
        raise ValueError("Log natural solo definido para x > 0")
    return math.log(x)
def potencia(x, y): return math.pow(x, y)
def raiz_cuadrada(x):
    if x < 0:
        raise ValueError("No se puede raíz cuadrada negativa")
    return math.sqrt(x)
def raiz_enesima(x, n): return x ** (1/n)
def factorial(n):
    if n < 0:
        raise ValueError("Factorial solo definido para enteros >= 0")
    return math.factorial(int(n))
def inverso(x):
    if x == 0:
        raise ValueError("No se puede calcular el inverso de 0")
    return 1/x
def seno_h(x): return math.sinh(x)
def coseno_h(x): return math.cosh(x)
def tangente_h(x): return math.tanh(x)
def combinatoria(n, r): return math.comb(int(n), int(r))
def obtener_pi(): return math.pi
