"""Funciones del examen de Programación Web (sin depender de Flask).

Precios en pesos chilenos. Los descuentos siempre generan montos enteros
porque cada tarro cuesta $9.000.
"""
from hmac import compare_digest

PRECIO_TARRO = 9_000
# Credenciales didácticas indicadas expresamente por el examen.
# NO utilizar este ejemplo como autenticación de una aplicación real.
USUARIOS_DEMO = {
    "juan": ("admin", "administrador"),
    "pepe": ("user", "usuario"),
}


def validar_entero(valor: str, nombre: str, minimo: int) -> int:
    """Convierte texto a entero; no acepta decimales ni valores vacíos."""
    valor = str(valor).strip()
    if not valor:
        raise ValueError(f"Debes ingresar {nombre}.")
    if not valor.isdecimal():
        raise ValueError(f"{nombre.capitalize()} debe ser un número entero.")
    numero = int(valor)
    if numero < minimo:
        raise ValueError(f"{nombre.capitalize()} debe ser mayor o igual a {minimo}.")
    return numero


def calcular_compra(nombre: str, edad: int, cantidad: int) -> dict:
    """Devuelve el detalle de una compra según los tramos del enunciado."""
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("Debes ingresar tu nombre.")
    if len(nombre) > 100:
        raise ValueError("El nombre no puede superar 100 caracteres.")
    if not isinstance(edad, int) or edad < 0:
        raise ValueError("La edad debe ser un número entero no negativo.")
    if not isinstance(cantidad, int) or cantidad < 1:
        raise ValueError("La cantidad debe ser un entero mayor o igual a 1.")
    porcentaje = 0 if edad < 18 else (15 if edad <= 30 else 25)
    subtotal = PRECIO_TARRO * cantidad
    descuento = subtotal * porcentaje // 100
    total = subtotal - descuento
    return {
        "nombre": nombre,
        "edad": edad,
        "cantidad": cantidad,
        "precio_unitario": PRECIO_TARRO,
        "porcentaje": porcentaje,
        "subtotal": subtotal,
        "descuento": descuento,
        "total": total,
    }


def verificar_usuario(usuario: str, clave: str) -> str | None:
    """Texto exacto del examen en caso exitoso; None si falla."""
    credenciales = USUARIOS_DEMO.get(usuario)
    if credenciales is None:
        return None
    clave_esperada, rol = credenciales
    if not compare_digest(clave, clave_esperada):
        return None
    return f"Bienvenido {rol} {usuario}"


def pesos(monto: int) -> str:
    """Formato legible de pesos chilenos para la interfaz."""
    return "$" + f"{monto:,}".replace(",", ".")
