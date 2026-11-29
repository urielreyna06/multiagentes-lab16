Contrato de API:

1. **agregar(tareas, titulo)**:
   - Función que agrega una tarea a la lista de tareas.
   - Recibe: `tareas` (lista de tareas), `titulo` (cadena de texto).
   - Retorna: un diccionario con la información de la tarea recién agregada.
   - Requiere: `titulo` no vacío.

2. **pendientes(tareas)**:
   - Función que devuelve una lista de tareas.

Prioridades permitidas:
- Alta
- Media
- Baja

Valor por defecto:
- La prioridad por defecto es "media".

Rechazo de valores inválidos (ValueError):
- Si el `titulo` está vacío, se lanzará un ValueError.

Pruebas a crear:

1. Prueba válida:
   - Agregar una tarea con un título válido y verificar que se agrega correctamente.
   - Verificar que el diccionario de la tarea incluye el id, título y estado "pendiente".

2. Prueba inválida:
   - Intentar agregar una tarea con un título vacío y verificar que se lanza un ValueError.
   - Verificar que no se agrega ninguna tarea y que no hay ninguna tarea pendiente.

3. Prueba de regresión:
   - Agregar una tarea y verificar que se agrega correctamente.
   - Eliminar la tarea y verificar que no se muestra en las tareas pendientes.
   - Modificar el título de la tarea y verificar que se actualiza en la lista de tareas pendientes.