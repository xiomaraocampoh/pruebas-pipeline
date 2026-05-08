import unittest
import calculadora

class TestSumar(unittest.TestCase):
    def test_sumar_positivos(self):
        self.assertEqual(calculadora.sumar(2, 3), 5)

class TestRestar(unittest.TestCase):
    def test_restar(self):
        self.assertEqual(calculadora.restar(3, 2), 1)

class TestMultiplicar(unittest.TestCase):
    def test_multiplicar(self):
        self.assertEqual(calculadora.multiplicar(2, 3), 6) 

class TestDividir(unittest.TestCase):
    def test_dividir(self):
        self.assertEqual(calculadora.dividir(4, 2), 2)  

if __name__ == '__main__':
    unittest.main()
