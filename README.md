# 🛰️ Proyecto Kepler: Limpieza y Procesamiento de Datos

Este repositorio contiene la resolución de los desafíos prácticos del Satélite 02: Kepler, enfocado en la transición de datos "sucios" (del mundo real) a información estructurada y lista para el análisis.
---
### 📌 Contexto del Desafío
---
En el análisis de datos, la información rara vez llega perfecta. Este proyecto simula un escenario donde recibimos una lista de registros (ventas/préstamos) que contienen:

* Valores nulos (None): Datos no registrados.

* Valores negativos: Errores de entrada de datos.

* Datos desordenados: Información que requiere categorización para ser útil.

### 🛠️ Habilidades Aplicadas
---
A lo largo de estos ejercicios, he implementado las siguientes técnicas de Python:

* Control de Flujo: Uso de if, elif y else para la toma de decisiones lógica.

* Estructuras de Datos: Manipulación de listas y diccionarios anidados.

* Funciones Modulares: Creación de bloques de código reutilizables y con una única responsabilidad.

* Limpieza de Datos: Filtrado de ruido y valores inconsistentes.

* Formateo de Salida: Presentación de reportes limpios mediante f-strings y redondeo de decimales.

### 📂 Estructura del Proyecto
---
El código se divide en cuatro etapas fundamentales que transforman los datos:

1. limpiar_datos: Filtra la lista original eliminando None y valores <= 0.

2. calcular_estadisticas: Procesa la lista limpia para obtener el total, promedio, máximo y mínimo.

3. clasificar_ventas: Segmenta los datos en categorías (Baja, Media, Alta) según umbrales dinámicos.

4. generar_reporte: La función principal que orquesta el flujo completo y muestra los resultados por consola.

### 🧠 Aprendizajes Clave
---
Aprendí que separar la lógica en funciones pequeñas facilita la creación del código.

Robustez: La importancia de verificar si una lista está vacía antes de realizar cálculos para evitar errores de división por cero.


Este proyecto es parte de mi formación en Data Analytics. ¡Gracias por visitarlo! 🚀
