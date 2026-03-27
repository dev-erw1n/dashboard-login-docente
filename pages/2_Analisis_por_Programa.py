import streamlit as st
import plotly.express as px
from utils import load_data 
import pandas as pd

st.set_page_config(page_title="Análisis por Programa", layout="wide")
st.title("💻 Análisis Detallado por Programa")


try:
    df = load_data()
    if df.empty:
        st.warning("No hay datos cargados para mostrar.")
        st.stop()
except Exception as e:
    st.error(f"Error al cargar datos: {e}")
    st.stop()


lista_programas = df['programa'].unique()
programa_seleccionado = st.selectbox(
    "Selecciona un Programa para analizar:",
    sorted(lista_programas)
)

st.divider()

if programa_seleccionado:
    
    
    df_filtrado = df[df['programa'] == programa_seleccionado].copy()
    
    st.header(f"Análisis del Programa: {programa_seleccionado}")

    
    st.metric(
        label=f"Total Logins para {programa_seleccionado}", 
        value=f"{len(df_filtrado):,}"
    )

    
    tab1, tab2, tab3 = st.tabs([
        "Análisis por Profesor", 
        "Análisis por Mes (Detallado)",
        "Dispersión de Datos"
    ])

    with tab1:
        st.subheader("Actividad por Profesor")
        
        
        logins_profesor = df_filtrado['profesor_id'].value_counts().head(25)
        fig_prof = px.bar(
            logins_profesor,
            x=logins_profesor.index,
            y=logins_profesor.values,
            title=f"Top 25 Profesores con más logins en {programa_seleccionado}",
            labels={'y': 'Número de Logins', 'x': 'ID Profesor'}
        )
        st.plotly_chart(fig_prof, use_container_width=True)
        
        
        st.subheader("Logins por Profesor y Mes")
        logins_prof_mes = df_filtrado.groupby(['profesor_id', 'mes_nombre'])['logid'].count().unstack(fill_value=0)
       
        meses_orden = ['July', 'August', 'September', 'October', 'November', 'December']
        columnas_presentes = [mes for mes in meses_orden if mes in logins_prof_mes.columns]
        logins_prof_mes = logins_prof_mes[columnas_presentes]
        st.dataframe(logins_prof_mes, use_container_width=True)

    with tab2:
        st.subheader("Análisis Mensual Específico")
        
     
        meses_orden = ['July', 'August', 'September', 'October', 'November', 'December']
        lista_meses_programa = df_filtrado['mes_nombre'].unique()
        
        meses_ordenados = sorted(lista_meses_programa, key=lambda m: meses_orden.index(m) if m in meses_orden else -1)
        
        mes_seleccionado = st.selectbox(
            "Selecciona un Mes:",
            meses_ordenados
        )
        
        if mes_seleccionado:
           
            df_mes = df_filtrado[df_filtrado['mes_nombre'] == mes_seleccionado]
            
            st.metric(
                label=f"Total Logins en {mes_seleccionado}",
                value=f"{len(df_mes):,}"
            )
            
            col_mes_1, col_mes_2 = st.columns(2)
            
            with col_mes_1:
                
                st.subheader(f"Logins por Día de la Semana ({mes_seleccionado})")
                logins_dia_semana = df_mes['dia_semana'].value_counts()
                dias_ordenados = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                logins_dia_semana = logins_dia_semana.reindex(dias_ordenados).fillna(0)
                
                fig_dias = px.bar(
                    logins_dia_semana, x=logins_dia_semana.index, y=logins_dia_semana.values,
                    labels={'y': 'Total Logins', 'x': 'Día de la Semana'}
                )
                st.plotly_chart(fig_dias, use_container_width=True)

            with col_mes_2:
                
                st.subheader(f"Logins por Hora del Día ({mes_seleccionado})")
                logins_hora = df_mes['hora_dia'].value_counts().sort_index()
                fig_horas = px.bar(
                    logins_hora, x=logins_hora.index, y=logins_hora.values,
                    labels={'y': 'Total Logins', 'x': 'Hora del Día (0-23)'}
                )
                st.plotly_chart(fig_horas, use_container_width=True)
            
            st.divider()
            
           
            st.subheader(f"Top 10 Profesores en {mes_seleccionado} para {programa_seleccionado}")
            top_10_mes = df_mes['profesor_id'].value_counts().head(10).reset_index()
            top_10_mes.columns = ['ID Profesor', 'Logins en el Mes']
            top_10_mes.index += 1
            st.table(top_10_mes)

    with tab3:
        
        st.subheader("Dispersión de Logins Diarios")
        
        
        logins_por_dia = df_filtrado.set_index('timestamp').resample('D')['logid'].count()
        logins_por_dia = logins_por_dia[logins_por_dia > 0] 
        
        fig_box = px.box(
            logins_por_dia,
            y=logins_por_dia.values,
            title=f"Dispersión de Logins Diarios en {programa_seleccionado}",
            labels={'y': 'Total Logins por Día'},
            points="all" 
        )
        st.plotly_chart(fig_box, use_container_width=True)