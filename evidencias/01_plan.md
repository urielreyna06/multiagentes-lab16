1) Contrato de API (firmas de agregar con el nuevo parámetro prioridad, pendientes y filtrar_por_prioridad):

    ```python
    def agregar(tareas, titulo, prioridad='media'):
        # Agrega una tarea a la lista de tareas con una prioridad por defecto 'media'
        pass

    def pendientes(tareas):
        # Devuelve una lista de tareas pendientes
        pass

    def filtrar_por_prioridad(tareas, prioridad):
        # Filtra las tareas por una prioridad específica
        pass
    ```

2) Prioridades permitidas:
    - alta
    - media
    - baja

3) Valor por defecto:
    - prioridad='media'

4) Rechazo de valores inválidos:
    - Si la prioridad no es 'alta', 'media' o 'baja', lance un ValueError

5) Pruebas a crear (lista de nombres y qué verifica cada una):

    - prioridad por defecto:
        - Verifica que la tarea se agrega con la prioridad 'media' por defecto.
    
    - prioridad inválida:
        - Verifica que se lanza un ValueError si se proporciona una prioridad inválida.
    
    - filtro:
        - Verifica que las tareas filtradas por una prioridad específica coinciden con las esperadas.
    
    - regresión de la API antigua:
        - Verifica que las funciones pendientes y agregar siguen funcionando correctamente después de la adición de la prioridad y filtrado.