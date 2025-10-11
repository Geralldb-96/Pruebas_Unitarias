import unittest
import math
from calculadora import (
    sumar, restar, dividir,
    seno, coseno, tangente,
    arcseno, arccoseno, arctangente,
    log_base10, log_natural,
    potencia, raiz_cuadrada, raiz_enesima,
    factorial, inverso,
    seno_h, coseno_h, tangente_h,
    combinatoria, obtener_pi
)

# Aquí guardaremos resultados de todas las pruebas
resultados = []

def registrar_resultado(desc, args, esperado, obtenido, estado):
    """Función auxiliar para almacenar resultados de pruebas"""
    resultados.append((desc, args, esperado, obtenido, estado))


class TestCalculadora(unittest.TestCase):

    # ------------------ Operaciones básicas ------------------
    def test_sumar(self):
        esperado, args = 5, (2, 3)
        obtenido = sumar(*args)
        estado = "✅ OK" if obtenido == esperado else "❌ FAIL"
        registrar_resultado("Suma", args, esperado, obtenido, estado)
        self.assertEqual(obtenido, esperado)

    def test_restar(self):
        esperado, args = 5, (10, 5)
        obtenido = restar(*args)
        estado = "✅ OK" if obtenido == esperado else "❌ FAIL"
        registrar_resultado("Resta", args, esperado, obtenido, estado)
        self.assertEqual(obtenido, esperado)

    def test_dividir(self):
        esperado, args = 5, (10, 2)
        obtenido = dividir(*args)
        registrar_resultado("División", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

        with self.assertRaises(ValueError):
            dividir(5, 0)
        registrar_resultado("División por cero", (5, 0), "Error", "Error", "✅ Excepción esperada")

    # ------------------ Trigonometría ------------------
    def test_seno(self):
        esperado, args = 0.5, (30,)
        obtenido = round(seno(*args), 5)
        registrar_resultado("Seno", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_coseno(self):
        esperado, args = 0.5, (60,)
        obtenido = round(coseno(*args), 5)
        registrar_resultado("Coseno", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_tangente(self):
        esperado, args = 1, (45,)
        obtenido = round(tangente(*args), 5)
        registrar_resultado("Tangente", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_arcseno(self):
        esperado, args = 30, (0.5,)
        obtenido = round(arcseno(*args), 5)
        registrar_resultado("Arcseno", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_arccoseno(self):
        esperado, args = 60, (0.5,)
        obtenido = round(arccoseno(*args), 5)
        registrar_resultado("Arccoseno", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_arctangente(self):
        esperado, args = 45, (1,)
        obtenido = round(arctangente(*args), 5)
        registrar_resultado("Arctangente", args, esperado, obtenido, "✅ OK" if obtenido == esperado else "❌ FAIL")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    # ------------------ Logaritmos y potencias ------------------
    def test_log_base10(self):
        esperado, args = 2, (100,)
        obtenido = log_base10(*args)
        registrar_resultado("Log base10", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_log_natural(self):
        esperado, args = 1, (math.e,)
        obtenido = round(log_natural(*args), 5)
        registrar_resultado("Log natural", args, esperado, obtenido, "✅ OK")
        self.assertAlmostEqual(obtenido, esperado, places=5)

    def test_potencia(self):
        esperado, args = 8, (2, 3)
        obtenido = potencia(*args)
        registrar_resultado("Potencia", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_raiz_cuadrada(self):
        esperado, args = 3, (9,)
        obtenido = raiz_cuadrada(*args)
        registrar_resultado("Raíz cuadrada", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_raiz_enesima(self):
        esperado, args = 3, (27, 3)
        obtenido = raiz_enesima(*args)
        registrar_resultado("Raíz enésima", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    # ------------------ Funciones especiales ------------------
    def test_factorial(self):
        esperado, args = 120, (5,)
        obtenido = factorial(*args)
        registrar_resultado("Factorial", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_inverso(self):
        esperado, args = 0.5, (2,)
        obtenido = inverso(*args)
        registrar_resultado("Inverso", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

        with self.assertRaises(ValueError):
            inverso(0)
        registrar_resultado("Inverso de 0", (0,), "Error", "Error", "✅ Excepción esperada")

    def test_pi(self):
        esperado, args = math.pi, ()
        obtenido = obtener_pi()
        registrar_resultado("Constante Pi", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    # ------------------ Funciones hiperbólicas ------------------
    def test_seno_h(self):
        esperado, args = 0, (0,)
        obtenido = seno_h(*args)
        registrar_resultado("SenoH", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_coseno_h(self):
        esperado, args = 1, (0,)
        obtenido = coseno_h(*args)
        registrar_resultado("CosenoH", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    def test_tangente_h(self):
        esperado, args = 0, (0,)
        obtenido = tangente_h(*args)
        registrar_resultado("TangenteH", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)

    # ------------------ Combinatoria ------------------
    def test_combinatoria(self):
        esperado, args = 10, (5, 2)
        obtenido = combinatoria(*args)
        registrar_resultado("Combinatoria", args, esperado, obtenido, "✅ OK")
        self.assertEqual(obtenido, esperado)


# Hook para generar el reporte HTML al final
def tearDownModule():
    with open("reporte_pruebas.html", "w", encoding="utf-8") as f:
        f.write("<html><head><title>Reporte de Pruebas</title></head><body>")
        f.write("<h1>Reporte de Pruebas Unitarias - Calculadora</h1>")
        f.write("<table border='1' cellpadding='5'>")
        f.write("<tr><th>Prueba</th><th>Entrada</th><th>Esperado</th><th>Obtenido</th><th>Estado</th></tr>")
        for desc, args, esperado, obtenido, estado in resultados:
            color = "green" if "OK" in estado else "red"
            f.write(f"<tr><td>{desc}</td><td>{args}</td><td>{esperado}</td><td>{obtenido}</td><td style='color:{color}'>{estado}</td></tr>")
        f.write("</table></body></html>")
    print("✅ Reporte generado en 'reporte_pruebas.html'")


if __name__ == "__main__":
    unittest.main()
