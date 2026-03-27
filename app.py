import streamlit as st
from utils import load_data
import plotly.express as px
import pandas as pd


st.set_page_config(
    page_title="Dashboard Principal",
    page_icon="📊",
    layout="wide"
)


def home_page():
    
    st.title("Dashboard de Actividad Docente 📊")
    st.markdown("Bienvenido al panel de visualización de profesores.")

    
    try:
        df = load_data()
        if df.empty:
            st.warning("No se pudieron cargar los datos. Revisa `utils.py`.")
            st.stop()
    except Exception as e:
        st.error(f"Error fatal al cargar datos: {e}")
        st.stop()

    
    with st.container(border=True):
        st.subheader("Indicadores Clave (Totales)")
        
        total_logins = len(df)
        total_profesores = df['profesor_id'].nunique()
        total_programas = df['programa'].nunique()

        col1, col2, col3 = st.columns(3)
        col1.metric("Total de Logins (Registros)", f"{total_logins:,}")
        col2.metric("Profesores Únicos", f"{total_profesores:,}")
        col3.metric("Programas Únicos", f"{total_programas:,}")
    
    st.divider()

    
    col_info, col_chart = st.columns([0.4, 0.6])

    with col_info:
        
        with st.container(border=True):
            st.subheader("Acerca de esta Aplicación")
            st.markdown("""
            Esta aplicación visualiza los indicadores clave de los ingresos (logins)
            de los docentes a la plataforma (Agosto-Diciembre 2024).

            **Utilice la barra lateral para navegar:**

            * **Indicadores Generales:** Métricas y gráficos globales.
            * **Análisis por Programa:** Filtros interactivos.
            """)
        
       
        with st.expander("Ver Muestra de Datos Crudos"):
            st.dataframe(df.head(), use_container_width=True)

    with col_chart:
        
        with st.container(border=True):
            st.subheader("Actividad General de Logins por Día")
            
            logins_por_dia = df.set_index('timestamp').resample('D')['logid'].count().reset_index()
            logins_por_dia.columns = ['Fecha', 'Número de Logins']
            
            fig = px.line(
                logins_por_dia, 
                x='Fecha', 
                y='Número de Logins', 
                title="Tendencia de Logins Diarios (Total)"
            )
            fig.update_layout(xaxis_title='Fecha', yaxis_title='Número de Logins')
            st.plotly_chart(fig, use_container_width=True)


pages = [
    st.Page(home_page, title="Inicio", icon="🏠"), 
    st.Page("pages/1_Indicadores_Generales.py", title="Indicadores Generales", icon="📈"),
    st.Page("pages/2_Analisis_por_Programa.py", title="Análisis por Programa", icon="💻")
]

pg = st.navigation(pages)


pg.run()