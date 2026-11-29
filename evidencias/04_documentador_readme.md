# README.md

## Contrato de API

Este proyecto proporciona una interfaz de API para gestionar tareas con diferentes prioridades. Los métodos definidos en el contrato incluyen:

- `agregar(tareas, titulo, prioridad='media')`: Agrega una tarea a la lista de tareas con una prioridad por defecto 'media'. Si la prioridad no es 'alta', 'media' o 'baja', se lanza un ValueError.
- `pendientes(tareas)`: Devuelve una lista de tareas pendientes.
- `filtrar_por_prioridad(tareas, prioridad)`: Filtra las tareas por una prioridad específica.

### Prioridades permitidas

- alta
- media
- baja

### Valor por defecto

- prioridad='media'

### Rechazo de valores inválidos

- Se lanza un ValueError si la prioridad proporcionada no está en la lista de prioridades permitidas.

### Pruebas a crear

1. **prioridad por defecto**:
   - Verifica que la tarea se agrega con la prioridad 'media' por defecto.

2. **prioridad inválida**:
   - Verifica que se lanza un ValueError si se proporciona una prioridad inválida.

3. **filtro**:
   - Verifica que las tareas filtradas por una prioridad específica coinciden con las esperadas.

4. **regresión de la API antigua**:
   - Verifica que las funciones pendientes y agregar siguen funcionando correctamente después de la adición de la prioridad y filtrado.

## Instalación y Uso

1. **Instalación**:
   - El proyecto no requiere instalación adicional, ya que se proporciona solo el código en un archivo.

2. **Uso**:
   - Para agregar una tarea, llame a la función `agregar(tareas, titulo, prioridad='media')`.
   - Para obtener todas las tareas pendientes, llame a la función `pendientes(tareas)`.
   - Para filtrar tareas por prioridad, llame a la función `filtrar_por_prioridad(tareas, prioridad)`.

## Ejemplos de Uso

```python
# Ejemplo de uso de agregar
tareas = []
agregar(tareas, "Comprar leche")
agregar(tareas, "Ir al supermercado", "alta")

# Ejemplo de uso de pendientes
pendientes = pendientes(tareas)
print(pendientes)

# Ejemplo de uso de filtrar_por_prioridad
tareas_bajas = filtrar_por_prioridad(tareas, "baja")
print(tareas_bajas)
```

## Consideraciones

- La prioridad de las tareas se almacena en un diccionario dentro de la lista de tareas.
- Las tareas tienen un identificador único, que se genera automáticamente al agregar una nueva tarea.
- El código se ha estructurado para que las funciones pendientes y agregar sigan funcionando correctamente después de la adición de la prioridad y filtrado.

## Documentación

Para obtener más detalles sobre el uso de la API, consulte el contrato de API definido en el código.