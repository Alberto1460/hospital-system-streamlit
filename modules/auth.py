# Autenticación de roles
import streamlit as st
from database import consulta_supabase

def login():
    st.title('🔐 Login de Acceso')
    usuario = st.text_input('Ingresa tu usuario')
    password = st.text_input('Ingresa tu clave de acceso', type='password')
    boton = st.button('Iniciar sesión')
    return usuario, password, boton

def validar_usuario(usuario, password):
    response = consulta_supabase('roles', '*')
    for i in response.data:
        if usuario == i['usuario'] and password == i['password']:
            return i['rol']
    else:
        return None
        
