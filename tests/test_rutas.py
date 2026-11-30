"""Pruebas de integración con el test client de Flask (requiere pip install)."""
import unittest

from main import app


class TestRutas(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_inicio_y_dos_enlaces(self):
        r = self.client.get("/")
        t = r.get_data(as_text=True)
        self.assertEqual(r.status_code, 200)
        self.assertIn('href="/ejercicio1"', t)
        self.assertIn('href="/ejercicio2"', t)

    def test_paginas_get(self):
        for ruta in ("/ejercicio1", "/ejercicio2", "/instrucciones"):
            with self.subTest(ruta=ruta): self.assertEqual(self.client.get(ruta).status_code, 200)

    def test_compra_ejemplo(self):
        t = self.client.post("/ejercicio1", data={"nombre":"Felipe","edad":"32","cantidad":"10"}).get_data(as_text=True)
        self.assertIn("$90.000", t)
        self.assertIn("$22.500", t)
        self.assertIn("$67.500", t)
        self.assertIn("Felipe", t)

    def test_compra_menor(self):
        t = self.client.post("/ejercicio1", data={"nombre":"Ana","edad":"17","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("$9.000", t)
        self.assertIn("0 %", t)

    def test_compra_limite_18(self):
        t = self.client.post("/ejercicio1", data={"nombre":"Ana","edad":"18","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("15 %", t)
        self.assertIn("$7.650", t)

    def test_compra_limite_30(self):
        t = self.client.post("/ejercicio1", data={"nombre":"Ana","edad":"30","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("15 %", t)
        self.assertIn("$7.650", t)

    def test_compra_limite_31(self):
        t = self.client.post("/ejercicio1", data={"nombre":"Ana","edad":"31","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("25 %", t)
        self.assertIn("$6.750", t)

    def test_formulario_edad_decimal(self):
        t = self.client.post("/ejercicio1",data={"nombre":"Ana","edad":"20.5","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("número entero", t)
        self.assertNotIn("Resultado de la compra", t)

    def test_formulario_nombre_vacio(self):
        t = self.client.post("/ejercicio1",data={"nombre":" ","edad":"18","cantidad":"1"}).get_data(as_text=True)
        self.assertIn("Debes ingresar tu nombre", t)

    def test_formulario_cantidad_cero(self):
        t = self.client.post("/ejercicio1",data={"nombre":"Ana","edad":"25","cantidad":"0"}).get_data(as_text=True)
        self.assertIn("mayor o igual a 1", t)

    def test_xss_nombre_escapado(self):
        t = self.client.post("/ejercicio1", data={"nombre":"<script>alert(1)</script>","edad":"18","cantidad":"1"}).get_data(as_text=True)
        self.assertNotIn("<script>alert(1)</script>", t)
        self.assertIn("&lt;script&gt;", t)

    def test_login_juan(self):
        t = self.client.post("/ejercicio2",data={"usuario":"juan","contrasena":"admin"}).get_data(as_text=True)
        self.assertIn("Bienvenido administrador juan", t)

    def test_login_pepe(self):
        t = self.client.post("/ejercicio2",data={"usuario":"pepe","contrasena":"user"}).get_data(as_text=True)
        self.assertIn("Bienvenido usuario pepe", t)

    def test_login_incorrecto(self):
        t = self.client.post("/ejercicio2",data={"usuario":"juan","contrasena":"incorrecta"}).get_data(as_text=True)
        self.assertIn("Usuario o contraseña incorrectos", t)
        self.assertNotIn("Bienvenido administrador", t)

    def test_login_sin_clave(self):
        t = self.client.post("/ejercicio2",data={"usuario":"juan","contrasena":""}).get_data(as_text=True)
        self.assertIn("Usuario o contraseña incorrectos", t)
        self.assertNotIn("Bienvenido", t)

    def test_login_campos_vacios(self):
        t = self.client.post("/ejercicio2",data={"usuario":"","contrasena":""}).get_data(as_text=True)
        self.assertIn("Usuario o contraseña incorrectos", t)

    def test_login_cruzado(self):
        for u, c in (("juan", "user"), ("pepe", "admin"), ("felipe", "123")):
            with self.subTest(usuario=u):
                t = self.client.post("/ejercicio2",data={"usuario":u,"contrasena":c}).get_data(as_text=True)
                self.assertIn("Usuario o contraseña incorrectos", t)
                self.assertNotIn("Bienvenido", t)

    def test_no_se_expone_password_en_formulario(self):
        t = self.client.post("/ejercicio2",data={"usuario":"juan","contrasena":"mal"}).get_data(as_text=True)
        self.assertNotIn('value="mal"', t)

    def test_error_404(self):
        self.assertEqual(self.client.get("/no-existe").status_code, 404)


if __name__ == "__main__":
    unittest.main()
