Basado en el requerimiento y el plan proporcionados, aquí tienes el código actualizado con el contrato de API y las pruebas solicitadas. El código incluye el manejo de prioridades y las pruebas correspondientes.

```python
# tareas.py

def agregar(tareas, titulo, prioridad="media"):
    prioridades_validas = {"alta", "media", "baja"}
    if prioridad not in prioridades_validas:
        raise ValueError(f"Prioridad no válida. Debe ser '{prioridades_validas}'")

    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")

    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    return list(tareas)

# tests.py

import unittest

class TareasTestCase(unittest.TestCase):
    def test_agregar_valida(self):
        tareas = []
        tarea = agregar(tareas, "Hacer la compra")
        self.assertEqual(tarea, {"id": 1, "titulo": "Hacer la compra", "prioridad": "media"})
        self.assertEqual(pendientes(tareas), [{"id": 1, "titulo": "Hacer la compra", "prioridad": "media"}])

    def test_agregar_invalido_titulo_vacio(self):
        tareas = []
        with self.assertRaises(ValueError) as context:
            agregar(tareas, "")
        self.assertEqual(str(context.exception), "Título obligatorio")
        self.assertEqual(pendientes(tareas), [])

    def test_agregar_invalido_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError) as context:
            agregar(tareas, "Hacer la compra", "altares")
        self.assertEqual(str(context.exception), "Prioridad no válida. Debe ser 'alta', 'media' o 'baja'")
        self.assertEqual(pendientes(tareas), [])

    def test_agregar_valida_multiple(self):
        tareas = []
        tarea1 = agregar(tareas, "Hacer la compra")
        tarea2 = agregar(tareas, "Llamar al médico")
        self.assertEqual(tarea1, {"id": 1, "titulo": "Hacer la compra", "prioridad": "media"})
        self.assertEqual(tarea2, {"id": 2, "titulo": "Llamar al médico", "prioridad": "media"})
        self.assertEqual(pendientes(tareas), [{"id": 1, "titulo": "Hacer la compra", "prioridad": "media"}, {"id": 2, "titulo": "Llamar al médico", "prioridad": "media"}])

    def test_eliminar_tarea(self):
        tareas = [{"id": 1, "titulo": "Hacer la compra", "prioridad": "media"}]
        tarea = pendientes(tareas).pop()
        self.assertEqual(pendientes(tareas), [])
        with self.assertRaises(ValueError) as context:
            agregar(tareas, tarea["titulo"])
        self.assertEqual(str(context.exception), "Título obligatorio")

    def test_modificar_titulo(self):
        tareas = [{"id": 1, "titulo": "Hacer la compra", "prioridad": "media"}]
        tarea = pendientes(tareas).pop()
        nueva_tarea = agregar(tareas, "Llamar al médico", tarea["prioridad"])
        self.assertEqual(pendientes(tareas), [{"id": 1, "titulo": "Llamar al médico", "prioridad": "media"}])
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "Llamar al médico", "prioridad": "media"})

if __name__ == '__main__':
    unittest.main()
```

Este código incluye el contrato de API y las pruebas solicitadas. La clase `TareasTestCase` en `tests.py` contiene	tests para las funcionalidades `agregar`, `pendientes`, y la gestión de prioridades.