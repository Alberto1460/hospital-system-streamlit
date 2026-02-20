import streamlit as st
from database import consulta_supabase

def mostrar_datos_pacientes():
    st.subheader('Visualización de datos de pacientes')

    # Seleccionar que el paciente tenga historial
    doctores_bd = consulta_supabase('doctores', '*')
    lista_doctores = [d['nombre'] for d in doctores_bd.data]
    pacientes_bd = consulta_supabase('pacientes', '*')
    lista_pacientes = [d['nombre'] for d in pacientes_bd.data]
    citas_pacientes = consulta_supabase('citas', '*')
    citas_pacientes = [d['doctor'] for d in citas_pacientes.data]
    lista_citas_pacientes = list(set(citas_pacientes))
    lista_pacientes_unicos = list(set(lista_pacientes))
    lista_doctores_unicos = list(set(lista_doctores))
    if lista_doctores_unicos:
        doctor = st.selectbox('Selecciona el nombre del doctor',  lista_doctores_unicos)
        citas_registradas = 0
        for i in lista_doctores:
            if i == doctor:
                citas_registradas += 1
        st.write(f'El doctor {doctor} tiene {citas_registradas} citas asignadas en el sistema')
        st.markdown("## 📊 Resumen General")
        
        col1, col2, col3 = st.columns(3)

        with col1:
            st.write("👨‍⚕️ Doctores activos")
            st.subheader(len(lista_doctores_unicos))

        with col2:
            st.write("📅 Citas totales")
            st.subheader(len(lista_citas_pacientes))

        with col3:
            st.write("🧑 Pacientes registrados")
            st.subheader(len(lista_pacientes_unicos))

        st.markdown("## 📊 Distribución de citas por doctor")

        # Contar citas por doctor
        conteo_doctores = {}

        for d in lista_citas_pacientes:
            if d in conteo_doctores:
                conteo_doctores[d] += 1
            else:
                conteo_doctores[d] = 1

        st.bar_chart(conteo_doctores)

        st.divider()
        st.markdown(
            "<p style='text-align:center; font-size:20px; color:gray;'>"
            "Este proyecto es dedicado para mi novia Linda Jael 💜"
            "</p>",
            unsafe_allow_html=True
        )


    else:
        st.error('El sistema no tiene citas registradas')


def main_visualizacion():
    mostrar_datos_pacientes()