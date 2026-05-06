import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import glob

# Configuración de la página
st.set_page_config(
    page_title="Dashboard Producción Científica PhD",
    page_icon="🎓",
    layout="wide"
)

# Estilo CSS personalizado para mejorar la estética
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .css-1r6slb0 {
        padding: 2rem 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- CARGA DE DATOS ---
@st.cache_data
def load_data(data_path='pdh_produccion/'):
    files = glob.glob(os.path.join(data_path, "*_CvLAC.xlsx"))
    all_data = []
    sheets_to_read = ['GNC', 'DTeI', 'FRH', 'PASC', 'DP']
    
    if not files:
        st.error(f"No se encontraron archivos en la carpeta {data_path}")
        return pd.DataFrame()

    for file in files:
        # Extraer nombre del profesor del nombre del archivo
        profesor_name = os.path.basename(file).replace("_CvLAC.xlsx", "")
        
        try:
            excel_file = pd.ExcelFile(file)
            for sheet in sheets_to_read:
                if sheet in excel_file.sheet_names:
                    df_sheet = pd.read_excel(file, sheet_name=sheet)
                    # Agregar columnas requeridas
                    df_sheet['Nombre_Profesor'] = profesor_name
                    df_sheet['Tipo_Produccion'] = sheet
                    all_data.append(df_sheet)
        except Exception as e:
            st.warning(f"Error procesando el archivo {file}: {e}")

    if not all_data:
        return pd.DataFrame()
        
    final_df = pd.concat(all_data, ignore_index=True)
    
    # Limpieza básica
    final_df['Año'] = pd.to_numeric(final_df['Año'], errors='coerce')
    # Eliminar registros sin título o sin año relevante (opcional, pero mejora visualización)
    final_df = final_df.dropna(subset=['Título / Nombre del Producto', 'Año'])
    final_df['Año'] = final_df['Año'].astype(int)
    
    return final_df

# Carga inicial
df = load_data()

# --- SIDEBAR / FILTROS ---
st.sidebar.header("🔍 Filtros de Visualización")

if not df.empty:
    # Filtro de Profesor
    profesores_list = sorted(df['Nombre_Profesor'].unique())
    selected_profs = st.sidebar.multiselect(
        "Seleccionar Profesor(es):",
        options=profesores_list,
        default=profesores_list[:5] if len(profesores_list) > 5 else profesores_list
    )

    # Filtro de Años (Numéricos)
    st.sidebar.markdown("---")
    st.sidebar.write("📅 Rango de Años:")
    min_year_val = int(df['Año'].min())
    max_year_val = int(df['Año'].max())
    
    col_year1, col_year2 = st.sidebar.columns(2)
    with col_year1:
        start_year = st.number_input("Inicio:", min_value=min_year_val, max_value=max_year_val, value=min_year_val)
    with col_year2:
        end_year = st.number_input("Fin:", min_value=min_year_val, max_value=max_year_val, value=max_year_val)

    st.sidebar.markdown("---")
    # Filtro de Tipo de Producción
    tipos_list = df['Tipo_Produccion'].unique()
    selected_types = st.sidebar.multiselect(
        "Tipo de Producción:",
        options=tipos_list,
        default=list(tipos_list)
    )

    # Aplicar filtros
    df_filtered = df[
        (df['Nombre_Profesor'].isin(selected_profs)) &
        (df['Año'].between(start_year, end_year)) &
        (df['Tipo_Produccion'].isin(selected_types))
    ]

    # --- DASHBOARD PRINCIPAL ---
    st.title("🎓 Dashboard de Producción Científica PhD")
    st.markdown("---")

    # KPIs
    kpi1, kpi2, kpi3 = st.columns(3)
    
    total_productos = len(df_filtered)
    total_profesores = df_filtered['Nombre_Profesor'].nunique()
    promedio_prod = total_productos / total_profesores if total_profesores > 0 else 0

    kpi1.metric("Total Productos", f"{total_productos:,}")
    kpi2.metric("Profesores en Muestra", f"{total_profesores}")
    kpi3.metric("Promedio Productos/Prof", f"{promedio_prod:.2f}")

    st.markdown("### 📊 Análisis de Producción")
    
    col1, col2 = st.columns(2)

    # 1. Evolución por Año
    with col1:
        st.subheader("Evolución Temporal")
        df_year = df_filtered.groupby('Año').size().reset_index(name='Cantidad')
        fig_year = px.line(df_year, x='Año', y='Cantidad', markers=True,
                           title="Producción Científica por Año",
                           template="plotly_white",
                           color_discrete_sequence=['#1f77b4'])
        fig_year.update_layout(xaxis_type='category')
        st.plotly_chart(fig_year, width='stretch')

    # 2. Distribución por Tipo
    with col2:
        st.subheader("Distribución por Tipo")
        df_type = df_filtered['Tipo_Produccion'].value_counts().reset_index()
        df_type.columns = ['Tipo', 'Cantidad']
        fig_pie = px.pie(df_type, values='Cantidad', names='Tipo', 
                         title="Producción por Categoría",
                         hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_pie, width='stretch')

    # 3. Top 10 Subcategorías
    st.subheader("🔝 Top 10 Subcategorías más Frecuentes")
    df_sub = df_filtered['Subcategoría (Tipo de Producto)'].value_counts().head(10).reset_index()
    df_sub.columns = ['Subcategoría', 'Cantidad']
    fig_sub = px.bar(df_sub, y='Subcategoría', x='Cantidad', orientation='h',
                     title="Subcategorías de Mayor Impacto",
                     color='Cantidad',
                     color_continuous_scale='Blues')
    fig_sub.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig_sub, width='stretch')

    # --- TABLA DE DATOS ---
    st.markdown("---")
    st.subheader("🔍 Explorador de Datos Detallado")
    st.dataframe(df_filtered, width='stretch')

else:
    st.error("No se pudieron cargar datos. Verifique la estructura de los archivos y la carpeta.")
