
import unittest
from pathlib import Path


# Directorio raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Directorio que contiene el sitio web
SRC_DIR = BASE_DIR / "src"


class TestAgendaTurnos(unittest.TestCase):

    def test_archivos_obligatorios(self):
        """Comprueba que existan los archivos principales."""
        archivos = [
            "index.html",
            "styles.css",
            "verificacion.html"
        ]

        for archivo in archivos:
            with self.subTest(archivo=archivo):
                self.assertTrue(
                    (SRC_DIR / archivo).is_file(),
                    f"Falta el archivo {archivo}"
                )

    def test_especialidades(self):
        """Comprueba la sección de especialidades."""
        html = (SRC_DIR / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn('id="especialidades"', html)
        self.assertIn("Medicina general", html)
        self.assertIn("Pediatría", html)
        self.assertIn("Odontología", html)

    def test_horarios(self):
        """Comprueba que existan horarios simulados."""
        html = (SRC_DIR / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn('id="horarios"', html)
        self.assertIn("Horarios simulados", html)

    def test_formulario_demostrativo(self):
        """Comprueba que el formulario no envíe datos."""
        html = (SRC_DIR / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn('id="solicitud"', html)
        self.assertIn("<form", html)
        self.assertIn("disabled", html)

    def test_pagina_verificacion(self):
        """Comprueba el marcador de verificación."""
        html = (SRC_DIR / "verificacion.html").read_text(
            encoding="utf-8"
        )

        self.assertIn("AgendaTurnos", html)
        self.assertIn("SERVICIO_OK", html)

    def test_hoja_estilos(self):
        """Comprueba la existencia y referencia del CSS."""
        html = (SRC_DIR / "index.html").read_text(
            encoding="utf-8"
        )

        css = (SRC_DIR / "styles.css").read_text(
            encoding="utf-8"
        )

        self.assertIn('href="styles.css"', html)
        self.assertIn(".hero", css)
        self.assertIn(".contenedor", css)


if __name__ == "__main__":
    unittest.main()
