import unittest
from utils import saludo


class TestSaludo(unittest.TestCase):
    def test_saludo(self):
        self.assertEqual(saludo("Ana"), "Hola, Ana!")


if __name__ == "__main__":
    unittest.main()