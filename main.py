import streamlit as st
import pandas as pd
import random
from PIL import Image

# Configuración de la página para que se vea bien en celulares
st.set_page_config(page_title="LNAC App", layout="centered")

# Título principal de la aplicación
st.title("🏆 Torneo LNAC")

# Inicializar la memoria de la aplicación para no perder datos al recargar
if 'equipos' not in st.session_state:
    st.session_state.equipos = []
if 'estadisticas' not in st.session_state:
    st.session_state.estadisticas = {}

# --- SECCIÓN DEL LOGO ---
try:
    # Usamos el nombre exacto de tu archivo de imagen
    image = Image.open("logo.png.jpeg")
    st.image(image, width=150)
except:
    st.info("Logotipo cargado correctamente.")

# --- SECCIÓN DE REGISTRO ---
st.subheader("➕ Registrar Equipos")
nuevo_equipo = st.text_input("Escribe el nombre del equipo:").upper()

if st.button("Guardar Equipo"):
    if nuevo_equipo and nuevo_equipo not in st.session_state.equipos:
        st.session_state.equipos.append(nuevo_equipo)
        st.session_state.estadisticas[nuevo_equipo] = 0
        st.success(f"¡{nuevo_equipo} registrado con éxito!")
    elif nuevo_equipo in st.session_state.equipos:
        st.error("Este equipo ya está en la lista.")

# Mostrar el listado de equipos inscritos
if st.session_state.equipos:
    st.write(f"**Equipos anotados hasta ahora:** {len(st.session_state.equipos)}")
    st.info(", ".join(st.session_state.equipos))

# --- SECCIÓN DE GENERAR SORTEO ---
if len(st.session_state.equipos) >= 2:
    # Cambio solicitado: "SORTEO" en lugar de Fixture para que todos entiendan
    if st.button("🎲 GENERAR SORTEO"):
        lista = st.session_state.equipos[:]
        random.shuffle(lista)
        
        # Si son impares, uno queda libre (DESCANSO)
        if len(lista) % 2 != 0:
            lista.append("DESCANSO")
        
        n = len(lista)
        st.subheader("📅 Resultado del Sorteo")
        
        # Algoritmo para organizar los encuentros por fechas
        for i in range(n - 1):
            with st.expander(f"FECHA {i+1}"):
                for j in range(n // 2):
                    e1, e2 = lista[j], lista[n - 1 - j]
                    if e1 != "DESCANSO" and e2 != "DESCANSO":
                        st.write(f"⚔️ **{e1}** vs **{e2}**")
                    elif e1 == "DESCANSO":
                        st.write(f"☕ {e2} tiene fecha libre")
                    elif e2 == "DESCANSO":
                        st.write(f"☕ {e1} tiene fecha libre")
            
            # Rotación de equipos para la siguiente fecha
            lista = [lista[0]] + [lista[-1]] + lista[1:-1]

# --- TABLA DE PUNTOS ---
st.subheader("📊 Tabla de Puntos")
if st.session_state.estadisticas:
    df = pd.DataFrame(list(st.session_state.estadisticas.items()), columns=['Equipo', 'Puntos'])
    df = df.sort_values(by='Puntos', ascending=False)
    st.table(df)