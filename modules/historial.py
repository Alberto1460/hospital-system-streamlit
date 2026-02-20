import streamlit as st
from database import consulta_supabase, guardar_datos_base_datos

# Inicializar session_state
def inicializador_registro():
    if 'historial' not in st.session_state:
        st.session_state['historial'] = []

def registrar_historial():
    st.subheader('Registro de Historial Médico del Paciente')
    pacientes_db = consulta_supabase('pacientes', '*')
    doctores_db = consulta_supabase('doctores', '*')
    citas_db = consulta_supabase('citas', '*')
    historial_db = consulta_supabase('historial', '*')
    if pacientes_db and doctores_db:
        pacientes = [f['nombre'] for f in pacientes_db.data]
        paciente = st.selectbox('Selecciona un paciente', pacientes)
        # Pedir datos de consulta
        # List comprehension para extraer datos de citas
        datos_citas = [(datos['paciente'], datos['doctor'], datos['fecha'],
                       datos['motivo']) for datos in citas_db.data 
                       if datos['paciente'] == paciente]
        if datos_citas:
            cita = datos_citas[0]
            st.success(f'Bienvenido doctor {cita[1]} el paciente acude a consulta por lo siguiente')
            st.write(f'Motivo: ', cita[3])
            # Evaluaciones del medico
            diagnostico = st.text_input('Ingrese su valoración')
            tratamiento = st.text_input('Ingrese el tratamiento para el paciente')

            # Realizar validaciones antes de guardar los datos
            if st.button('Registrar historial médico'):
                if diagnostico.strip() != '' and tratamiento.strip() != '':
                    paciente_registrado = [d['paciente'] for d in historial_db.data if paciente == d['paciente']]
                    if paciente not in paciente_registrado:
                        historial_paciente = {
                            'paciente': paciente,
                            'doctor': cita[1],
                            'fecha_consulta': cita[2],
                            'sintomas': cita[3],
                            'diagnostico': diagnostico,
                            'tratamiento': tratamiento
                        }
                        resultado = guardar_datos_base_datos('historial', historial_paciente)
                        if resultado:
                            st.success(f'Su informe del paciente {paciente} ha sido guardado correctamente')
                            st.session_state['historial'].append(historial_paciente)
                        elif resultado == False:
                            st.error('Los datos no se guardaron en la Base de Datos')
                        else:
                            st.error(resultado)
                    else:
                        st.warning('El paciente ya tiene historial medico')
                else:
                    st.warning('Escriba información válida')
        else:
            st.error('El paciente no tiene citas médicas registradas')
    else:
        st.warning('Registre un usuario y un doctor para registrar historial clínico')
        return

def imprimir_historial():
    if st.session_state['historial']:
        st.subheader('Historial médico')
        st.dataframe(st.session_state['historial'])
        st.session_state['historial'] = []

def main_historial():
    inicializador_registro()
    registrar_historial()
    imprimir_historial()