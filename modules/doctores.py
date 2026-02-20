# Importar las librerías necesarias
import streamlit as st
from database import conectar_supabase
from database import guardar_datos_base_datos

# ------------------------------------
# Inicializar el diccionario doctores
# ------------------------------------
def inicializar_lista():
    if 'doctores' not in st.session_state:
        st.session_state['doctores'] = []

# ----------------------------------------------
# Función para registrar doctores en el Sistema 
# ----------------------------------------------
def registro_doctores():
    st.subheader('Registro de doctores 🧑🏻‍⚕️')
    col1, col2 = st.columns([2, 1])
    
    with col1:
        nombre = st.text_input('Nombre del doctor')
        especialidad = st.text_input('Especialidad médica del doctor')
        cedula = st.text_input('Cédula del doctor')

        if st.button('Registrar médico'):
            registro_doctor = {'nombre':nombre,
                            'especialidad':especialidad,
                            'cedula':cedula}
            # conexión a la base de datos
            supabase = conectar_supabase()

            # Pedir un response de la base de datos para verificar si el médico ha sigo registrado antes
            response = supabase.table('doctores').select('cedula').eq('cedula', cedula).execute()
            if not response.data:
                if all(parte.isalpha() for parte in nombre.split()):
                    if especialidad.strip() != '' and all(char.isalpha() or char.isspace() for char in especialidad):
                        if cedula.isdigit():
                            # Mandar datos a la base datos
                            resultado = guardar_datos_base_datos('doctores', registro_doctor)
                            if resultado:
                                st.session_state['doctores'].append(registro_doctor)
                                st.success('Su registro ha sido asignado')
                                st.session_state['doctores'] = []
                            elif resultado == False:
                                st.error('Error al cargar la información')
                            else:
                                st.error(resultado)
                        else:
                            st.warning('Ingresa una cédula válida')
                    else:
                        st.warning('Ingresé su especialidad de forma concreta')
                else:
                    st.warning('El nombre no es válido')
            else:
                st.error('El doctor ya ha sido registrado')
    
        with col2:
            st.image('assets/imagen_doctor.png', width=300)


def main_doctores():
    inicializar_lista()
    registro_doctores()