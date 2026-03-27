import streamlit as st
import plotly.express as px
from utils import load_data 
import pandas as pd

st.set_page_config(page_title="Indicadores Generales", layout="wide")
st.title("📈 Indicadores Generales y Totales")


try:
    df = load_data()
    if df.empty:
        st.warning("No hay datos cargados para mostrar.")
        st.stop()
except Exception as e:
    st.error(f"Error al cargar datos: {e}")
    st.stop()


total_logins = len(df)
total_profesores = df['profesor_id'].nunique()
total_programas = df['programa'].nunique()

st.subheader("KPIs Totales (Agosto a Diciembre 2024)")
col1, col2, col3 = st.columns(3)
col1.metric("Total de Logins (Registros)", f"{total_logins:,}")
col2.metric("Total de Profesores Únicos", f"{total_profesores:,}")
col3.metric("Total de Programas (Deptos)", f"{total_programas:,}")

st.divider()


tab1, tab2, tab3 = st.tabs([
    "Logins por Programa", 
    "Logins por Mes", 
    "Top 100 Profesores"
])

with tab1:
    
    st.subheader("Total de Logins por Programa")
    logins_programa = df['programa'].value_counts().sort_values(ascending=False)
    fig_prog = px.bar(
        logins_programa, 
        x=logins_programa.index, 
        y=logins_programa.values,
        title="Logins por Programa (Departamento)",
        labels={'y': 'Número de Logins', 'x': 'Programa'}
    )
    st.plotly_chart(fig_prog, use_container_width=True)

with tab2:
    
    st.subheader("Tendencia de Logins por Mes")
    logins_mes = df.groupby('mes_nombre')['logid'].count().reset_index()
   
    meses_orden = ['July', 'August', 'September', 'October', 'November', 'December']
    logins_mes['mes_nombre'] = pd.Categorical(logins_mes['mes_nombre'], categories=meses_orden, ordered=True)
    logins_mes = logins_mes.sort_values('mes_nombre')
    
    fig_mes = px.line(
        logins_mes, 
        x='mes_nombre', 
        y='logid', 
        title="Total Logins por Mes",
        labels={'logid': 'Número de Logins', 'mes_nombre': 'Mes'},
        markers=True
    )
    fig_mes.update_layout(xaxis_title='Mes', yaxis_title='Número de Logins')
    st.plotly_chart(fig_mes, use_container_width=True)

with tab3:
    
    st.subheader("Top 100 Profesores con Más Logins")
    top_100_profes = df['profesor_id'].value_counts().head(100).reset_index()
    top_100_profes.columns = ['ID Profesor', 'Número de Logins']
    top_100_profes.index += 1 
    st.dataframe(top_100_profes, use_container_width=True, height=500)