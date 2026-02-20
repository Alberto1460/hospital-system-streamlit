# --------------------------------------------------------------------------
# Función para conectar a la base de datos simplemente importando la función
# --------------------------------------------------------------------------
import streamlit as st
def conectar_supabase():
    from supabase import create_client

    #1. Datos de conexión a supabase
    url = st.secrets['SUPABASE_URL']
    key = st.secrets['SUPABASE_ANON_KEY']
    
    return create_client(url, key)

def guardar_datos_base_datos(tabla, datos):
    supabase = conectar_supabase()
    try: 
        response = supabase.table(tabla).insert(datos).execute()
        
        if not response.data:
            return False
        return True

    except Exception as e:
        st.error(f'Error al guardar en Supabase: {e}')
        return False
    
    
def consulta_supabase(tabla, columna):
    # Conectarse a la base de datos
    supabase = conectar_supabase()

    # Verificar que la base de datos mande los datos correctamente
    try:
        # Consulta a la base de datos
        response = supabase.table(tabla).select(columna).execute()
        return response
    except Exception as e:
        return e

