# Importar librerías necesarias para la app
import streamlit as st
import datetime
from database import consulta_supabase, guardar_datos_base_datos

# ----------------------------------------------------------------------------
# Función para inicializar la lista de citas dentro de session_state
# ----------------------------------------------------------------------------
def inicializar_cita():
    # Verifica si la clave 'citas' no existe en session_state
    # Si no existe, se crea como una lista vacía
    if 'citas' not in st.session_state:
        st.session_state['citas'] = []

# ----------------------------------------------------------------------------
# Función para registrar citas médicas
# ----------------------------------------------------------------------------
def registrar_cita_medica():
    # Subtítulo que se muestra en la interfaz
    st.subheader('Ingresar datos para registrar cita médica')

    # Consultas a la base de datos para obtener pacientes, doctores y citas
    response_pacientes = consulta_supabase('pacientes', 'nombre')
    response_doctores = consulta_supabase('doctores', 'nombre')
    response_citas = consulta_supabase('citas', '*')

    # Validación: si no hay pacientes o no hay doctores registrados,
    # se muestra una advertencia y se detiene la ejecución
    if not response_pacientes.data or not response_doctores.data:
        st.warning('Error no se ha registrado a paciente o doctor')
        return
    
    # Se extraen los nombres de pacientes y doctores desde la respuesta de Supabase
    pacientes = [i['nombre'] for i in response_pacientes.data]
    doctores = [i['nombre'] for i in response_doctores.data]

    # Selectbox para seleccionar el paciente y el doctor
    paciente_seleccionado = st.selectbox('Selecciona un paciente', pacientes)
    doctor_seleccionado = st.selectbox('Selecciona un doctor', doctores)

    # Definición del rango de fechas permitidas para la cita
    min_fecha = datetime.date.today()
    max_fecha = min_fecha + datetime.timedelta(days=30)

    # Inputs para capturar la fecha, hora y motivo de la cita
    fecha = st.date_input('Fecha de cita', min_value=min_fecha, max_value=max_fecha)
    hora = st.time_input('Selecciona la hora de tu cita', value=datetime.time(9, 0))
    motivo = st.text_input('Motivo de la cita')

    # ===============================
    # Creación de dos columnas para los botones
    # ===============================
    col1, col2 = st.columns(2)

    # Columna izquierda: botón para registrar la cita en sesión
    with col1:
        if st.button('Registrar cita'):
            # Se construye el diccionario con los datos de la cita
            cita = {
                'paciente': paciente_seleccionado,
                'doctor': doctor_seleccionado,
                'fecha': fecha.isoformat(),
                'hora': hora.strftime('%H:%M:%S'),
                'motivo': motivo
            }

            # Validación para evitar citas en fin de semana
            if fecha.weekday() not in [5, 6]:
                # Validación del motivo: no vacío y sin números
                if motivo.strip() != '' and not any(char.isdigit() for char in motivo):
                    # Verifica si la cita ya existe comparando paciente, doctor y fecha
                    existe = any(
                        c['paciente'] == cita['paciente'] and
                        c['doctor'] == cita['doctor'] and
                        c['fecha'] == cita['fecha']
                        for c in response_citas.data
                    )
                    # Si la cita no existe, se guarda en session_state
                    if not existe:
                        st.session_state['citas'].append(cita)
                        st.success('Cita registrada en sesión')
                    else:
                        # Mensaje si la cita ya está registrada
                        st.error('Su cita ya se encuentra registrada en el Sistema')
                else:
                    # Mensaje si el motivo no es válido
                    st.warning('Ingresa un motivo válido')
            else:
                # Mensaje si la fecha corresponde a fin de semana
                st.warning('No se permiten citas en fin de semana')

    # Columna derecha: botón para guardar las citas en la base de datos
    with col2:
        if st.button('Guardar en Base de Datos'):
            # Verifica si existen citas registradas en session_state
            if st.session_state['citas']:
                for i in st.session_state['citas']:
                    resultado = guardar_datos_base_datos('citas', i)
                if resultado:
                    st.success('Los datos se guardaron en la Base de Datos')
                    st.session_state['citas'] = []
                else:
                    st.error(resultado)
            else:
                # Mensaje si no hay citas para guardar
                st.warning('No hay citas para guardar')


# ----------------------------------------------------------------------------
# Función para mostrar el historial de citas registradas en session_state
# ----------------------------------------------------------------------------
def mostrar_cita():
    # Subtítulo del historial
    st.subheader('Historial de citas')
    # Si existen citas en session_state, se muestran en una tabla
    if st.session_state['citas']:
        st.dataframe(st.session_state['citas'])

# ----------------------------------------------------------------------------
# Función principal que ejecuta el módulo de citas
# ----------------------------------------------------------------------------
def main_citas():
    # Inicializa la lista de citas
    inicializar_cita()
    # Ejecuta el formulario de registro de citas
    registrar_cita_medica()
    # Muestra el historial de citas
    mostrar_cita()
