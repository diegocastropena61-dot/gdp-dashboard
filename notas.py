import streamlit as st
import sqlite3
from datetime import datetime

# --- CONFIGURACIÓN DE BASE DE DATOS ---
def init_db():
    conn = sqlite3.connect('notas_msg.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS mensajes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  remitente TEXT, 
                  contenido TEXT, 
                  fecha TEXT)''')
    conn.commit()
    conn.close()

def guardar_mensaje(usuario, texto):
    conn = sqlite3.connect('notas_msg.db')
    c = conn.cursor()
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M")
    c.execute("INSERT INTO mensajes (remitente, contenido, fecha) VALUES (?, ?, ?)", 
              (usuario, texto, ahora))
    conn.commit()
    conn.close()

def obtener_mensajes():
    conn = sqlite3.connect('notas_msg.db')
    c = conn.cursor()
    c.execute("SELECT remitente, contenido, fecha FROM mensajes ORDER BY id DESC")
    datos = c.fetchall()
    conn.close()
    return datos

# --- INTERFAZ DE USUARIO ---
st.set_page_config(page_title="Tablón de Notas Compartidas", page_icon="📝")
init_db()

st.title("📝 Notas y Mensajes")
st.markdown("Deja un mensaje o una nota para otros usuarios.")

# Identificación simple
usuario = st.sidebar.text_input("Tu Nombre:", value="Anónimo")

# Área de escritura
with st.container():
    nuevo_mensaje = st.text_area("Escribe tu nota aquí...", placeholder="Ej: No olviden revisar el informe...")
    if st.button("Enviar Nota"):
        if nuevo_mensaje.strip():
            guardar_mensaje(usuario, nuevo_mensaje)
            st.success("Nota publicada")
            st.rerun()
        else:
            st.warning("El mensaje no puede estar vacío.")

st.divider()

# Visualización estilo "Post-it" o Notas
st.subheader("Tablón Reciente")
mensajes = obtener_mensajes()

# Mostrar mensajes en columnas para dar estilo de notas
cols = st.columns(2)
for i, msg in enumerate(mensajes):
    with cols[i % 2]:
        st.info(f"**{msg[0]}** \n{msg[1]}  \n\n*<small>{msg[2]}</small>*", icon="📌")