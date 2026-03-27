import streamlit as st
import pandas as pd


@st.cache_data  
def load_data():
    """
    Carga, limpia y prepara los datos del CSV.
    """
    try:
       
        df = pd.read_csv('loggedin_2024_2_docentes.csv')
        
       
        df.dropna(subset=['department'], inplace=True)
        
      
        df['timestamp'] = pd.to_datetime(df['timecreated'], unit='s')
        
       
        df = df[df['timestamp'] >= '2024-07-01']
        
       
        df.rename(columns={
            'department': 'programa',
            'userid': 'profesor_id'
        }, inplace=True)
        
       
        df['mes_nombre'] = df['timestamp'].dt.month_name()
        df['dia_semana'] = df['timestamp'].dt.day_name()
        df['hora_dia'] = df['timestamp'].dt.hour
        
        
        columnas_necesarias = [
            'logid', 'timestamp', 'profesor_id', 'programa', 
            'mes_nombre', 'dia_semana', 'hora_dia'
        ]
        df = df[columnas_necesarias]
        
        return df

    except FileNotFoundError:
        st.error(f"Error: No se encontró el archivo 'loggedin_2024_2_docentes.csv'.")
        st.error("Por favor, asegúrate de que el archivo esté en la misma carpeta que 'app.py'.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Ocurrió un error inesperado al cargar los datos: {e}")
        return pd.DataFrame()