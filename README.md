# Dashboard Interactivo: Análisis Exploratorio de la esperanza de vida
Este proyecto transforma el Análisis Exploratorio de Datos (EDA) desarrollado en la Tarea 3 en una aplicación web interactiva construida con Python y Streamlit, orientada a audiencias no técnicas (directivos y líderes de Gestión Humana). El dashboard permite explorar los factores asociados a la rotación laboral mediante filtros dinámicos, métricas resumen, visualizaciones interactivas, validación estadística y una narrativa ejecutiva en lenguaje claro.

Para este análisis se utilizo un conjunto de datos llamado LIFE EXPECTANCY DATA de kaggle que tiene 2938 registros y 22 variables.
# Acceso al Dashboard 
https://tarea4dashboard-552iihhnugjmyx5n6gasqh.streamlit.app/

# Captura del dashboard
<img width="1356" height="612" alt="image" src="https://github.com/user-attachments/assets/0bff7a8b-52f4-45de-8a1d-ce9f9a045e00" />
<img width="1366" height="550" alt="image" src="https://github.com/user-attachments/assets/5bb1c281-0a64-4629-b34e-f6eda2db0401" />

# Instalación y ejecución local
1. Instalar Python 3.10 o superior desde https://www.python.org (en Windows, marcar la opción Add Python to PATH).
2. Descargar o clonar este repositorio y abrir una terminal en la carpeta del proyecto.
3. Instalar las librerías:

pip install -r requirements.txt

4. Ejecutar la aplicación:streamlit run app.py
Abrir en el navegador la dirección http://localhost:8501 (usualmente se abre automaticamente).

# Hallazgos
 #### ¿Qué analicé?
Revisé la información de esperanza de vida y desarrollo usando datos ya depurados, equilibrando las escalas de distintas variables para compararlas de forma justa, 
resumiendo los patrones principales del conjunto de datos y analizando cada gráfico con información tratada para cumplir los objetivos del estudio.

#### ¿Qué encontré?
Encontré diferencias claras en la variabilidad y magnitud de variables como la esperanza de vida
y el nivel económico (*GDP*): la esperanza de vida se mueve en un rango más acotado,
mientras que el ingreso económico presenta saltos muy amplios entre países. Además,
se observan dinámicas propias en las condiciones de salud y una menor expectativa de vida en los adultos en ciertos contextos.

#### ¿Qué significa?
Significa que no podemos leer todos los indicadores bajo la misma regla ni mirar solo promedios generales, 
porque las diferencias de escala y las condiciones particulares de cada grupo o etapa de vida influyen en los resultados.
También implica que los datos faltantes no son un detalle menor: si existen vacíos relevantes y no se consideran, pueden distorsionar la lectura real del panorama.

#### ¿Qué se recomendaría?
En salud pública, conviene usar estos hallazgos como guía para orientar dónde enfocar acciones, 
recursos y programas de prevención, especialmente en los grupos con mayor rezago. Al mismo tiempo, 
se recomienda revisar y documentar con cuidado los valores faltantes antes de tomar decisiones importantes, 
evitando conclusiones apresuradas cuando falte información clave.

# Autor
Carol Marcela Lizarazo Sanchez· Programación para el análisis de datos · Universidad Nacional Abierta y a Distancia (UNAD) · Diciembre2026
