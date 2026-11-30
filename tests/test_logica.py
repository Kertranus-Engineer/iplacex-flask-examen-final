import unittest

from logica import PRECIO_TARRO, calcular_compra, pesos, validar_entero, verificar_usuario


class TestCompra(unittest.TestCase):
    def test_tarros_tienen_precio_solicitado(self):
        self.assertEqual(PRECIO_TARRO, 9000)

    def test_ejemplo_profesor_32_anos_10_tarros(self):
        r = calcular_compra("Felipe", 32, 10)
        self.assertEqual((r["subtotal"], r["descuento"], r["total"]), (90000, 22500, 67500))
        self.assertEqual(r["porcentaje"], 25)

    def test_menor_de_edad_sin_descuento(self):
        r = calcular_compra("Ana", 17, 2)
        self.assertEqual((r["porcentaje"], r["total"]), (0, 18000))

    def test_limite_de_18(self):
        r = calcular_compra("Ana", 18, 2)
        self.assertEqual((r["porcentaje"], r["descuento"], r["total"]), (15, 2700, 15300))

    def test_limite_de_30(self):
        r = calcular_compra("Ana", 30, 1)
        self.assertEqual((r["porcentaje"], r["total"]), (15, 7650))

    def test_limite_de_31(self):
        r = calcular_compra("Ana", 31, 1)
        self.assertEqual((r["porcentaje"], r["total"]), (25, 6750))

    def test_edad_cero(self):
        self.assertEqual(calcular_compra("Bebé", 0, 1)["total"], 9000)

    def test_cantidad_uno(self):
        self.assertEqual(calcular_compra("Ana", 99, 1)["total"], 6750)

    def test_cantidad_grande(self):
        self.assertEqual(calcular_compra("Ana", 30, 1000)["total"], 7_650_000)

    def test_nombre_vacio(self):
        with self.assertRaises(ValueError): calcular_compra(" ", 25, 2)

    def test_edad_negativa(self):
        with self.assertRaises(ValueError): calcular_compra("Ana", -1, 2)

    def test_cantidad_cero(self):
        with self.assertRaises(ValueError): calcular_compra("Ana", 20, 0)

    def test_cantidad_negativa(self):
        with self.assertRaises(ValueError): calcular_compra("Ana", 20, -1)

    def test_nombre_largo(self):
        with self.assertRaises(ValueError): calcular_compra("x" * 101, 20, 1)

    def test_pesos_chilenos(self):
        self.assertEqual(pesos(90000), "$90.000")

    def test_entero_valido(self):
        self.assertEqual(validar_entero(" 32 ", "la edad", 0), 32)

    def test_entero_decimal_invalido(self):
        with self.assertRaises(ValueError): validar_entero("1.5", "la edad", 0)

    def test_entero_vacio_invalido(self):
        with self.assertRaises(ValueError): validar_entero("", "la edad", 0)

    def test_entero_menos_uno_invalido(self):
        with self.assertRaises(ValueError): validar_entero("-1", "la edad", 0)

    def test_entero_cantidad_cero_invalido(self):
        with self.assertRaises(ValueError): validar_entero("0", "la cantidad", 1)


class TestAcceso(unittest.TestCase):
    def test_juan_administrador(self):
        self.assertEqual(verificar_usuario("juan", "admin"), "Bienvenido administrador juan")

    def test_pepe_usuario(self):
        self.assertEqual(verificar_usuario("pepe", "user"), "Bienvenido usuario pepe")

    def test_juan_password_incorrecto(self):
        self.assertIsNone(verificar_usuario("juan", "user"))

    def test_pepe_password_incorrecto(self):
        self.assertIsNone(verificar_usuario("pepe", "admin"))

    def test_usuario_desconocido(self):
        self.assertIsNone(verificar_usuario("ana", "admin"))

    def test_case_sensitive(self):
        self.assertIsNone(verificar_usuario("JUAN", "admin"))

    def test_no_login_vacio(self):
        self.assertIsNone(verificar_usuario("", ""))


if __name__ == "__main__":
    unittest.main()
