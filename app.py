import streamlit as st
import requests
from datetime import datetime

# ---------------- CONSTANTES ---------------- #
SALARIO_MIN = 2000000

METODOS = {
    "Método 50-30-20": {"necesidades": 0.5, "gustos": 0.3, "ahorro": 0.2},
    "Priorizar ahorro": {"ahorro": 0.4, "necesidades": 0.4, "gustos": 0.2},
    "Priorizar gustos": {"gustos": 0.4, "necesidades": 0.4, "ahorro": 0.2},
    "Priorizar obligaciones": {"necesidades": 0.6, "ahorro": 0.25, "gustos": 0.15}
}

# ---------------- API ---------------- #
@st.cache_data
def obtener_tasa_usd():
    try:
        url = "https://open.er-api.com/v6/latest/COP"
        respuesta = requests.get(url)
        datos = respuesta.json()

        tasa = datos["rates"]["USD"]
        tasa_cop = 1 / tasa
        fecha = datetime.now().strftime("%d/%m/%Y")

        return tasa_cop, fecha
    except:
        return None, None

# ---------------- UI ---------------- #

st.title("💰 Asistente Financiero")
st.write("Una herramienta simple para organizar tu dinero")

ingreso = st.number_input("Ingresa tu ingreso mensual (COP)", min_value=0.0)

metodo = st.selectbox("Elige un método", list(METODOS.keys()))

if st.button("Analizar"):

    tasa, fecha = obtener_tasa_usd()

    st.subheader("📊 Análisis")

    if tasa:
        ingreso_usd = ingreso / tasa
        st.write(f"💵 Dólar: {tasa:,.0f} COP")
        st.write(f"💰 Ingreso en USD: {ingreso_usd:.2f}")
    else:
        st.write("⚠️ No se pudo obtener la tasa")

    if ingreso < SALARIO_MIN:
        st.write("📉 Por debajo del salario mínimo")
    elif ingreso == SALARIO_MIN:
        st.write("📊 En salario mínimo")
    else:
        st.write("📈 Por encima del salario mínimo")

    st.subheader("💸 Distribución")

    distribucion = METODOS[metodo]

    for categoria, porcentaje in distribucion.items():
        valor = ingreso * porcentaje
        st.write(f"{categoria.capitalize()}: {valor:.2f} COP")

    st.subheader("🤖 Recomendación")

    if distribucion.get("ahorro", 0) < 0.2:
        st.write("⚠️ Intenta ahorrar más")
    else:
        st.write("✅ Buen equilibrio financiero")