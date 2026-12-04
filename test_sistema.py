"""Pruebas automatizadas de los módulos integrados."""

import unittest
from contextlib import redirect_stdout
from io import StringIO

from control import simular_presion
from registros import buscar_registro
from rendimiento import validar_funciones


class PruebasSistema(unittest.TestCase):
    """Verifica comportamientos originales de los módulos."""

    def test_presion_nominal(self):
        with redirect_stdout(StringIO()):
            resultado = simular_presion()
        self.assertAlmostEqual(resultado, 2.9)

    def test_presion_critica(self):
        salida = StringIO()
        with redirect_stdout(salida):
            resultado = simular_presion(6.0)
        self.assertEqual(resultado, 6.0)
        self.assertIn("CRÍTICO", salida.getvalue())
        self.assertNotIn("Lectura 2", salida.getvalue())

    def test_presion_purga(self):
        with redirect_stdout(StringIO()):
            resultado = simular_presion(5.0, 1)
        self.assertAlmostEqual(resultado, 4.2)

    def test_registro_nombre(self):
        direccion, registro = buscar_registro(" Voltaje L1 ")
        self.assertEqual(direccion, "0x00")
        self.assertEqual(registro["alarm_threshold"], 250)

    def test_registro_inexistente(self):
        self.assertIsNone(buscar_registro("0xff")[1])

    def test_equivalencia_hidraulica(self):
        self.assertIn("Presion alta", validar_funciones())


if __name__ == "__main__":
    unittest.main()
