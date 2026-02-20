import streamlit as st
from modules.pacientes import main_pacientes
from modules.doctores import main_doctores
from modules.citas import main_citas
from modules.historial import main_historial
from modules.visualizacion import main_visualizacion
from modules.auth import login, validar_usuario

if 'rol' not in st.session_state:
    st.session_state['rol'] = None

def main():
    st.sidebar.title("🏥 Navegación")

    st.sidebar.markdown("---")
    st.sidebar.subheader("📌 Módulos principales")

    opcion = st.sidebar.radio(
        "Selecciona una opción",
        ["Registro de pacientes", "Registro de citas", "Administración"]
    )

    # ----------------------------------
    # MÓDULOS SIN LOGIN
    # ----------------------------------

    if opcion == "Registro de pacientes":
        main_pacientes()

    elif opcion == "Registro de citas":
        main_citas()
    # -----------------------------------

    elif opcion == "Administración":

        # Si NO está autenticado
        if st.session_state['rol'] is None:
            usuario, password, boton = login()

            if boton:
                rol = validar_usuario(usuario, password)

                if rol is not None:
                    st.session_state['rol'] = rol
                    st.rerun()
                else:
                    st.error('Credenciales incorrectas')
        # Si YA está autenticado            
        else:

            rol = st.session_state['rol']
            # Blindar
            opcion_admin = None


            st.sidebar.markdown("---")
            st.sidebar.subheader("⚙️ Submódulos administrativos")
            
            # SUPER ADMIN
            if rol == 'superadmin':
                opcion_admin = st.sidebar.radio(
                    "Selecciona un submódulo",
                    ["Registrar doctores", "Historial clínico", "Panel de visualización"]
                )
            # ADMIN
            elif rol == 'admin':
                opcion_admin = st.sidebar.radio(
                    'Selecciona un submódulo', ['Registrar doctores', 'Panel de visualización'])
            
            # DOCTOR
            elif rol == 'usuario_doctor':
                opcion_admin = st.sidebar.radio(
                    'Selecciona un submódulo', ['Historial clínico']
                )
            
            # EJECUTAR MÓDULO SELECCIONADO
            if opcion_admin == 'Registrar doctores':
                main_doctores()
            elif opcion_admin == 'Historial clínico':
                main_historial()
            elif opcion_admin == 'Panel de visualización':
                main_visualizacion()
            else:
                st.warning("Rol no reconocido o no se asignó submódulo")


            # Botón cerrar sesión
            if st.sidebar.button('🚪Cerrar sesión'):
                st.session_state['rol'] = None
                st.rerun()


if __name__ == "__main__":
    main()
