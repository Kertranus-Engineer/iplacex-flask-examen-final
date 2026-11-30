# Examen final — Programación Web con Flask

Aplicación local con menú principal y dos formularios, según la evaluación final de Iplacex.

## Ejercicio 1: cálculo de compras

- Precio por tarro: **$9.000**.
- Edad menor de 18: **sin descuento**.
- De 18 a 30 años, ambos incluidos: **15 %** de descuento.
- Mayores de 30: **25 %** de descuento.
- Muestra cliente, subtotal, descuento y total a pagar.

Ejemplo de la pauta: Felipe, 32 años, 10 tarros → subtotal $90.000, descuento $22.500, total $67.500.

## Ejercicio 2: inicio de sesión

Dos usuarios de ejemplo definidos por el enunciado:

| Usuario | Contraseña | Resultado exacto |
| --- | --- | --- |
| `juan` | `admin` | `Bienvenido administrador juan` |
| `pepe` | `user` | `Bienvenido usuario pepe` |

Si la combinación es incorrecta, se muestra `Usuario o contraseña incorrectos`.

**Importante:** estas credenciales están especificadas por el profesor y solo sirven para un ejercicio local. No son un sistema de autenticación de producción.

## Requisitos

Python 3.10 o superior y acceso a internet *solo durante la instalación* de dependencias.

### Windows (rápido)

Abre `iniciar_windows.bat` o, desde PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Abre `http://127.0.0.1:5000`.

### Pruebas

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### Estructura

```text
main.py                 Rutas y formularios Flask
logica.py               Cálculos y verificación de usuarios
requirements.txt        Dependencia Flask
iniciar_windows.bat     Inicio sencillo para Windows
templates/              HTML (inicio, formularios, ayuda, 404)
static/styles.css       Estilos, botones morado y verde
tests/                  Pruebas de lógica y de formularios
```

Rutas: `/`, `/ejercicio1`, `/ejercicio2`, `/instrucciones` y página de error 404.

El servidor de desarrollo se limita a `127.0.0.1` y no debe exponerse en Internet. El proyecto se publica como **código fuente en GitHub**, no como un servicio de usuarios reales.
