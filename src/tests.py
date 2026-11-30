from unittest import TestCase, main

from classes import Citas


class TestCitas(TestCase):
    def setUp(self):
        self.c = Citas("")

    def test_generar_cita(self):
        self.assertEqual(self.c.generar_cita(), "Esta es una cita famosa")


if __name__ == "__main__":
    main()
