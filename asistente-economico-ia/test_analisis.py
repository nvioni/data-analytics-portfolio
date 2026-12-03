import unittest
from decimal import Decimal
from analisis import cargar, indicadores, comparar, escenario

class Pruebas(unittest.TestCase):
    def setUp(self):
        self.datos=cargar(); self.a=self.datos['2026-01']; self.b=self.datos['2026-02']
    def test_resultado(self): self.assertEqual(indicadores(self.b)['resultado_operativo'],300000)
    def test_contribucion(self): self.assertEqual(indicadores(self.b)['contribucion'],950000)
    def test_margen(self): self.assertAlmostEqual(indicadores(self.b)['margen_pct'],Decimal('41.3043478260869565'))
    def test_equilibrio(self): self.assertAlmostEqual(indicadores(self.b)['punto_equilibrio'],Decimal('1573684.210526315789'))
    def test_comparacion(self): self.assertEqual(comparar(self.a,self.b)['gastos_fijos'],50000)
    def test_escenario(self): self.assertEqual(escenario(self.b,cambio_costos=10)['resultado_operativo'],165000)
    def test_faltante(self):
        with self.assertRaises(ValueError): indicadores({'ventas':10})
    def test_ventas_cero(self): self.assertIsNone(indicadores(dict(self.b,ventas=0))['punto_equilibrio'])
    def test_contribucion_no_positiva(self): self.assertIsNone(indicadores(dict(self.b,ventas=100))['punto_equilibrio'])
    def test_variacion_invalida(self):
        with self.assertRaises(ValueError): escenario(self.b,cambio_ventas=-101)

if __name__=='__main__': unittest.main()
