import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)
    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    def test_prioridad_por_defecto(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_prioridad_valida(self):
        for p in ("alta", "media", "baja", "urgente"):
            self.assertEqual(agregar([], "Leer", p)["prioridad"], p)

    def test_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B")
        agregar(tareas, "C", "alta")
        self.assertEqual([t["titulo"] for t in filtrar_por_prioridad(tareas, "alta")], ["A", "C"])
        self.assertEqual([t["titulo"] for t in filtrar_por_prioridad(tareas, "media")], ["B"])
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [])

    def test_filtro_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    def test_pendientes_regresion(self):
        tareas = []
        agregar(tareas, "A", "baja")
        agregar(tareas, "B")
        self.assertEqual(len(pendientes(tareas)), 2)
        self.assertIsNot(pendientes(tareas), tareas)

if __name__ == "__main__":
    unittest.main()
