# Muchos podrán pensar como yo, pero ninguno como pienso yo.
# La vida no escoge como tratarte, la vida te trate como tu te des a respetar
# El mundo de tecnología no es difícil, sólo necesitas confiar en ti y en que eres capaz de hacerlo
# Tu cerebro siempre empujará hasta donde tu le digas donde llegar
# Vamos estamos orgullosos de tí, y lo estaremos siempre de ti.

import streamlit as st
from datetime import datetime
from database import conectar_supabase
# Importar lo necesario para utilizar supabase


# --------------------------------------------------------------------
# Función para crear en session_state un diccionario llamado pacientes
# --------------------------------------------------------------------
def pacientes():
    if 'pacientes' not in st.session_state:
        st.session_state['pacientes'] = []

# -----------------------------------------------------------------
# Función de Bienvenida al Sistema de Hospital System Josue Abarca
# -----------------------------------------------------------------
def bienvenida():
    #st.image('assets/fondo_hospital.png', width=120)
    st.title('Bienvenido a Hospital System Josue Abarca 🏥')
    st.markdown(""" <h5 style='color:#0b1c47; font-family:Arial; font-weight:600;'>
                Hospital System Josue Abarca te ofrece una calidad alta y\
                cómoda para el cuidado de lo mas importante que tienes tu salud 👨🏻‍⚕️ </h5>""", 
                unsafe_allow_html=True)
    st.markdown("""<h5 style='color:#0b1c47; font-family:Arial; font-weight:600;'>
                Recuerda que la salud compra el dinero, pero, el dinero no compra la saluda 🩺""",
                unsafe_allow_html=True)

# -----------------------------------------------
# Función para registrar pacientes en el Sistema
# -----------------------------------------------
def registro_pacientes():
    st.subheader('Registro de Pacientes')
    st.subheader('Ingresa los datos para registrar un paciente')

    # Agregamos columnas: 2/3 para formulario, 1/3 para imágenes
    col1, col2 = st.columns([2, 1])

    # Primer columna con los datos del paciente
    with col1:
        nombre = st.text_input('Ingresa nombre completo del paciente')
        edad = st.number_input('Ingresa la edad del paciente', min_value=1, max_value=120)
        genero = st.selectbox('Ingresa el género del paciente', ('M', 'F', 'Other'))
        glucosa = st.number_input('Ingresa el valor de tu glucosa')
        trigliceridos = st.number_input('Ingresa el valor de tus trigliceridos')
        colesterol_total = st.number_input('Ingresa el valor de tu colesterol')
        creatinina_suero = st.number_input('Ingresa el valor de tu creatina en suero')
        presion_sistolica = st.number_input('Ingresa el valor de tu presión sistólica', min_value=0, step=1)
        presion_diastolica = st.number_input('Ingresa el valor de tu presión diastólica', min_value=0, step=1)
        peso = st.number_input('Ingresa tu peso',)
        estatura = st.number_input('Ingresa tu altura')
        fecha_registro = datetime.now().date().isoformat()
    # Cerramos la columna 1 con los datos del paciente
    # ------------------------------------------------------------

    # ----------------------------------------------------------------
    # Abrimos la columna 2 con la imagen que aparece a lado derecho
    with col2:
        st.image('assets/imagen_medicinas.png', width=200)  
    # -------------------------------------------------------------------

    # --------------------------------------------------------------------
    # Nuevamente abrimos unas nuevas columnas que serán 50% y 50%
    col_b1, col_b2 = st.columns([1, 1])

    # En la columna 1 agregamos el botón de registrar paciente. Los datos se empaquetan en un diccionario
    with col_b1:
        if st.button('Registrar paciente en Navegación'):
            paciente = {
                        'nombre':nombre,
                        'edad':edad,
                        'genero':genero,
                        'glucosa': glucosa,
                        'trigliceridos': trigliceridos,
                        'colesterol_total': colesterol_total,
                        'creatinina_suero': creatinina_suero,
                        'presion_sistolica': presion_sistolica,
                        'presion_diastolica': presion_diastolica,
                        'peso': peso,
                        'estatura': estatura,
                        'fecha_registro': fecha_registro
                        }
            # Se hace la conexión a la base de datos mediante la importación de la función
            supabase = conectar_supabase()
            # -----------------------------------------------------------------------------
            # Se hace una consulta  a la base de datos, se selecciona el nombre de la tabla, de la columna
            # y con eq se hace una evaluación si el nombre que se ingresó por sistema es igual a uno
            # previamente registrado en el sistema lo regresa y resultado queda con un dicc de estos datos
            resultado = supabase.table('pacientes').select('nombre').eq('nombre', nombre).execute()
            # ---------------------------------------------------------------------------------------------

            # Si resultado regresa un dicc con nombres co .data, se activa el if que es True y se cumple
            # la instrucción que está dentro de el, donde nos dice que el paciente está registrado
            if resultado.data:
                st.error('Este paciente ya se encuentra registrado en la base de datos')
            # ----------------------------------------------------------------------------------------------
            # Si se regresa de data un dicc vacío se activa el else con las instrucciones    
            else:
                # Se valida con if que los datos ingresados sean correctos antes de ser guardados
                # Si nombre es diferente a un espacio vacío, tiene solo valores alfabéticos y espacios pasa
                if nombre.strip() != '' and all(char.isalpha() or char.isspace() for char in nombre):
                # ------------------------------------------------------------------------------------------
                    # Creamos una lista con el nombre de las columnas numéricas para validar para que tengan
                    # valores válidos es decir != de 0
                    lista_validar = ['edad', 'glucosa', 'trigliceridos', 'colesterol_total', 'creatinina_suero',
                                    'presion_sistolica', 'presion_diastolica', 'peso', 'estatura']
                    # Creamos una lista vacía para ir agregando si una columna cumple la condición se agrega
                    # un True sino la cumple se agrega un False que posteriormente se evaluará esta lista
                    # con all() para validar los datos antes de guardar.
                    validaciones = []
                    # --------------------------------------------------------------------------------------
                    # Se ocupará un ciclo for para recorrer los datos ingresados por el usuario, i recorre la lista
                    # validaciones y la variable i compara con el diccionario paciente lom siguiente. Si la variable i
                    # se encuentra en el diccionario y si en paciente la columna representada por la variable i tiene un
                    # valor != a 0. Si es afirmativo se agrega un True sino un False.
                    for i in lista_validar:
                        if i in paciente and paciente[i] != 0:
                            validaciones.append(True) 
                        else:
                            validaciones.append(False)
                    # ------------------------------------------------------------------------------------------
                    # Con all se evalúa la lista validaciones si todo es True entra al if y guarda el diccionario
                    # paciente en session_state con append.
                    if all(validaciones):
                        st.session_state['pacientes'].append(paciente)
                        st.success('El paciente ha sido registrado')
                    # Si al evaluar all encuentra un False se ejecutará el else, y mandará un error a consola
                    else:
                        st.error('Ingresa valores numéricos válidos')
                    # -------------------------------------------------------------------------------------------
                else:
                    st.warning(f'El {nombre} debe ser válido')
    # Aquí se agrega el otro 50% de la columna un botón para guardar los datos en la base de datos
    with col_b2:
        # Si se da click sobre este botón se aplica el if sobre si existe registros en session_state, si los hay
        # sigue adelante sino los hay declina la instrucción.
        if st.button('☁️ Guardar en Base de Datos'):
            if st.session_state['pacientes']:
                # Al verificar que hay datos en session_state se ejecuta la función guardar_supabase, que espera
                # un argumento de datos, se le mandan los datos registrados como argumentos y entra en acción def.
                guardar_supabase(st.session_state['pacientes'])
                st.session_state['pacientes'] = []
            else:
                st.warning('No hay pacientes para enviar')

    # Se ejecuta subheader para mostrar los registros hechos en session_state siempre y cuando existan registros
    st.subheader('Pacientes registrados')
    if st.session_state['pacientes']:
        st.dataframe(st.session_state['pacientes'])


def guardar_supabase(datos):
    # Llamar a la función conectar_supabase()
    supabase = conectar_supabase()

    # 1. Insertar datos
    try:
        # Se manda una consulta a la base de datos, con supabase se espera el response, indica que deben ir a tabla pacientes
        # insertar el argumento recibido de la función donde se ejecutó.
        response = supabase.table('pacientes').insert(datos).execute()
        if response.data:
            # Si la base de datos retorna data que es un dicc con los datos enviados, indica que los datos se han enviado
            # con éxito a la base de datos y manda a pantalla un anuncio de confirmación.
            st.success('Datos enviados correctamente a Supabase')
            # Se ocupa return para cerrar el try porque ya no hay mas que hacer.
            return True
        # Si else no regresa data significa que hubo un problema al mandar los datos. 
        # y devuelve un error a pantalla.
        else:
            st.error(f'⚠️ Supabase no devolvió datos. Error')
            # De nueva forma cierra con Return porque no hay nada mas que hacer
            return False
        # Con este except si falla algo no se nos cae el sistema, nos arroja el error que devuelve la base de datos
    except Exception as e:
        st.error(f'❌ Error de conexión o tabla: {e}')
        return False


# ---------------------------------------------------------------------
# Función para llamar las funciones de este modulo y mandarlas a app.py
# ---------------------------------------------------------------------
def main_pacientes():
    pacientes()
    bienvenida()
    registro_pacientes()