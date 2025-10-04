import streamlit as st
from streamlit_folium import st_folium
import folium

# --- Configuración de la Página ---
st.set_page_config(
    page_title="AetherGo",
    page_icon="🌍",
    layout="wide"
)

# --- Título y Descripción ---
st.title("AetherGo 🌍🚶‍♂️")
st.markdown("Encontrando la ruta más saludable en tu ciudad.")

# --- Creación del Mapa ---
# Coordenadas iniciales (Ej: Madrid)
INITIAL_COORDS = [40.416775, -3.703790]

# Crear un objeto de mapa base con Folium
m = folium.Map(location=INITIAL_COORDS, zoom_start=13)

# --- Renderizar el Mapa en Streamlit ---
st.header("Mapa de la Ciudad de Prueba")
st_data = st_folium(m, width=1000, height=500)

# Opcional: Mostrar datos si se hace clic en el mapa
if st_data['last_clicked']:
    st.write("Última coordenada clickeada:")
    st.write(st_data['last_clicked'])