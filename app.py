import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from scipy.signal import sawtooth

st.set_page_config(page_title="Generador de señales", layout="wide")

st.title("Generador de señales")
st.write("Ingresá los parámetros y visualizá la señal.")

# Sidebar con parámetros
st.sidebar.header("Parámetros")

signal_type = st.sidebar.selectbox(
    "Tipo de señal",
    ["Senoidal", "Cuadrada", "Triangular", "Diente de sierra", "Continua"]
)

A = st.sidebar.number_input("Amplitud", value=5.0, step=0.5)
f = st.sidebar.number_input("Frecuencia [Hz]", value=1000.0, step=100.0, min_value=0.1)
phi = st.sidebar.number_input("Fase [°]", value=0.0, step=5.0)
offset = st.sidebar.number_input("Offset", value=0.0, step=0.5)
periods = st.sidebar.slider("Períodos a mostrar", 1, 10, 2)
samples = st.sidebar.slider("Cantidad de muestras", 500, 5000, 2000, step=100)

duty = 0.5
sym = 0.5

if signal_type == "Cuadrada":
    duty = st.sidebar.slider("Duty cycle", 0.05, 0.95, 0.5, 0.01)

if signal_type == "Triangular":
    sym = st.sidebar.slider("Symmetry", 0.05, 0.95, 0.5, 0.01)

# Vector de tiempo
t = np.linspace(0, periods / f, samples)
theta = 2 * np.pi * f * t + np.deg2rad(phi)

# Generación de señal
if signal_type == "Senoidal":
    x = offset + A * np.sin(theta)

elif signal_type == "Cuadrada":
    x = offset + A * np.where(np.mod(theta, 2*np.pi) < 2*np.pi*duty, 1, -1)

elif signal_type == "Triangular":
    x = offset + A * sawtooth(theta, width=sym)

elif signal_type == "Diente de sierra":
    x = offset + A * sawtooth(theta, width=1.0)

elif signal_type == "Continua":
    x = np.full_like(t, offset + A)

# Gráfico
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t, x)
ax.axhline(0, linewidth=0.8)
ax.grid(True)
ax.set_title(f"Señal {signal_type}")
ax.set_xlabel("Tiempo [s]")
ax.set_ylabel("Amplitud")

st.pyplot(fig)

# Mostrar ecuación orientativa
st.subheader("Parámetros actuales")
st.write(f"**Amplitud:** {A}")
st.write(f"**Frecuencia:** {f} Hz")
st.write(f"**Fase:** {phi}°")
st.write(f"**Offset:** {offset}")

# Descargar datos
data = np.column_stack((t, x))
csv = "tiempo,amplitud\n" + "\n".join(f"{ti},{xi}" for ti, xi in data)

st.download_button(
    label="Descargar datos CSV",
    data=csv,
    file_name="senal.csv",
    mime="text/csv"
)