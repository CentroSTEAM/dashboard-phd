# 🎓 Dashboard de Producción Científica - Investigadores PhD

Esta aplicación es una herramienta interactiva diseñada para visualizar, analizar y realizar el seguimiento de la producción académica y científica de 42 profesores con doctorado (PhD) de nuestra institución.

El dashboard consolida datos provenientes de archivos CvLAC para ofrecer una visión clara del impacto investigativo a través de métricas clave y visualizaciones dinámicas.

## 🚀 Características
- **Métricas KPI**: Total de productos, profesores activos y promedio de producción por investigador.
- **Visualizaciones Dinámicas**:
    - Evolución de la producción por año.
    - Distribución por categoría de producto (GNC, DTeI, FRH, PASC, DP).
    - Top 10 de subcategorías con mayor impacto.
- **Filtros Interactivos**: Barra lateral para filtrar por profesor, rango de años (numérico) y tipo de producción.
- **Explorador de Datos**: Tabla detallada para búsqueda y descarga de registros.

## 🛠️ Tecnologías
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [Plotly](https://plotly.com/)

## 📦 Instalación y Uso Local

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/dashboard-phd.git
   ```
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecutar la aplicación:
   ```bash
   python -m streamlit run app.py
   ```

## 📂 Estructura de Datos
La aplicación procesa automáticamente los archivos `.xlsx` ubicados en la carpeta `pdh_produccion/`. Los archivos deben mantener la estructura de exportación estándar de CvLAC.
