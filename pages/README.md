Dashboard de inicio de sesión de Docentes 
Este proyecto es una aplicación web interactiva desarrollada con Streamlit para visualizar y analizar el comportamiento de los ingresos (logins) de los docentes a la plataforma educativa durante el periodo 2024-2.

El objetivo principal es transformar datos brutos de registros de servidor en información accionable, permitiendo identificar patrones de uso por departamento, días de la semana y franjas horarias.

Características:
Indicadores Clave (KPIs): Visualización rápida del total de logins, profesores únicos y programas académicos.

Análisis Temporal: Gráficos de líneas interactivos que muestran la tendencia de acceso diario.

Filtros Dinámicos: Capacidad de segmentar la información por programa académico.

Procesamiento de Datos: Limpieza automática de registros (manejo de valores nulos, conversión de timestamps Unix y extracción de atributos temporales).

Tecnologías Utilizadas
Python 3.x: Lenguaje principal.

Streamlit: Framework para la creación de la interfaz web.

Pandas: Manipulación y limpieza de datos.

Plotly Express: Generación de gráficos interactivos.

Estructura del Proyecto:
app.py: Archivo principal que contiene la configuración de la interfaz y la lógica de las páginas.

utils.py: Módulo de funciones auxiliares para la carga y transformación de datos.

loggedin_2024_2_docentes.csv: Conjunto de datos con los registros de acceso.

pages/: (Opcional) Carpeta para visualizaciones adicionales o indicadores específicos.