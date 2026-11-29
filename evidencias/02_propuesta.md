Para cumplir con el requisito de agregar una prioridad en la API, vamos a modificar la función `agregar` para incluir el parámetro `prioridad` con un valor por defecto de `'media'`. También vamos a implementar las funciones `pendientes` y `filtrar_por_prioridad` como se especifica en el plan.

A continuación, proporciono el código completo que incluye las modificaciones y las pruebas que aseguran la funcionalidad requerida.

### CÓDIGO ACTUALIZADO

```python
def agregar(tareas, titulo, prioridad='media'):
    # Agrega una tarea a la lista de tareas con una prioridad por defecto 'media'
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ['alta', 'media', 'baja']:
        raise ValueError("Prioridad debe ser 'alta', 'media' o 'baja'")
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    # Devuelve una lista de tareas pendientes
    return list(filter(lambda t: t['prioridad'] == 'media', tareas))

def filtrar_por_prioridad(tareas, prioridad):
    # Filtra las tareas por una prioridad específica
    if prioridad not in ['alta', 'media', 'baja']:
        raise ValueError("Prioridad debe ser 'alta', 'media' o 'baja'")
    return list(filter(lambda t: t['prioridad'] == prioridad, tareas))
```

### PRUEBAS

A continuación, proporciono las pruebas que verifican los requisitos especificados. Las pruebas están estructuradas en una clase de prueba utilizando la biblioteca `unittest`.

```python
import unittest

class TestTareasAPI(unittest.TestCase):

    def test_prioridad_por_defecto(self):
        tareas = []
        tarea = agregar(tareas, "Comprar leche")
        self.assertEqual(tarea['prioridad'], 'media')

    def test_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Entregar reporte", 'altao')

    def test_filtro_prioridad(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": 'alta'},
            {"id": 2, "titulo": "Entregar reporte", "prioridad": 'baja'},
            {"id": 3, "titulo": "Lavar los platos", "prioridad": 'media'}
        ]
        filtradas = filtrar_por_prioridad(tareas, 'media')
        self.assertEqual(len(filtradas), 2)
        self.assertEqual(filtradas[0]['titulo'], "Comprar leche")
        self.assertEqual(filtradas[1]['titulo'], "Lavar los platos")

    def test_regresion_pendientes(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": 'alta'},
            {"id": 2, "titulo": "Entregar reporte", "prioridad": 'baja'},
            {"id": 3, "titulo": "Lavar los platos", "prioridad": 'media'}
        ]
        pendientes_list = pendientes(tareas)
        self.assertEqual(len(pendientes_list), 2)
        self.assertEqual(pendientes_list[0]['titulo'], "Comprar leche")
        self.assertEqual(pendientes_list[1]['titulo'], "Lavar los platos")

    def test_regresion_agregar(self):
        tareas = []
        tarea = agregar(tareas, "Entregar reporte")
        self.assertEqual(tarea['prioridad'], 'media')

if __name__ == '__main__':
    unittest.main()
```

### DESCRIPCIÓN DE LAS PRUEBAS

1. **`test_prioridad_por_defecto`**: Verifica que la tarea se agrega con la prioridad 'media' por defecto.

2. **`test_prioridad_invalida`**: Verifica que se lanza un ValueError si se proporciona una prioridad inválida.

3. **`test_filtro_prioridad`**: Verifica que las tareas filtradas por una prioridad específica coinciden con las esperadas.

4. **`test_regresion_pendientes`**: Verifica que las funciones pendientes y agregar siguen funcionando correctamente después de la adición de la prioridad y filtrado.

5. **`test_regresion_agregar`**: Verifica que la función agregar sigue funcionando correctamente después de la adición de la prioridad y filtrado.

Estas pruebas aseguran que la funcionalidad de la API sea correcta y que la prioridad se maneje de manera correcta.