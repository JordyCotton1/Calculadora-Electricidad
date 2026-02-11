import streamlit as st
from PIL import Image

# ==============================
# ICONO EN VEZ DE RAYO
# ==============================
try:
    icono = Image.open("ico.png")
except:
    icono = "⚡"

st.set_page_config(page_title="Calculadora Eléctrica", page_icon=icono, layout="centered")

# ==============================
# ESTILO NEÓN + ANIMACIÓN GLOW
# ==============================
st.markdown("""
<style>

/* ==============================
   Animación Glow en LETRAS
============================== */
@keyframes glowText {
    0% { text-shadow: 0 0 5px #00ffff, 0 0 10px #00ffff; }
    50% { text-shadow: 0 0 15px #ff00ff, 0 0 30px #ff00ff; }
    100% { text-shadow: 0 0 5px #00ffff, 0 0 10px #00ffff; }
}

/* ==============================
   Fondo general
============================== */
body {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: #e5e7eb;
}

/* ==============================
   Glow para TODO el texto
============================== */
h1, h2, h3, h4, h5, h6, p, span, label, div, small {
    animation: glowText 2s infinite alternate;
}

/* ==============================
   Título principal
============================== */
h1 {
    color: #00ffff !important;
    text-align: center;
    font-size: 45px !important;
    font-weight: bold !important;
}

/* ==============================
   Subtítulos
============================== */
h2, h3 {
    color: #7c3aed !important;
    text-align: center;
    font-weight: bold;
}

/* ==============================
   Radio Buttons (Texto)
============================== */
.stRadio label {
    color: #22d3ee !important;
    font-weight: bold;
    font-size: 18px;
}

/* ==============================
   Inputs y Textarea
============================== */
.stTextInput input, .stTextArea textarea {
    background-color: #020617 !important;
    color: #00ffff !important;
    border: 2px solid #00ffff !important;
    border-radius: 12px !important;
    font-family: monospace;
    box-shadow: 0 0 12px #00ffff;
    animation: glowText 2s infinite alternate;
}

/* ==============================
   Botones
============================== */
.stButton button {
    background: linear-gradient(90deg, #7c3aed, #00ffff) !important;
    color: black !important;
    font-weight: bold !important;
    border-radius: 12px !important;
    border: none !important;
    padding: 10px 20px !important;
    box-shadow: 0 0 15px #00ffff;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px #ff00ff;
}

/* ==============================
   Separador Divider
============================== */
hr {
    border: 2px solid #00ffff !important;
    box-shadow: 0 0 12px #00ffff;
}

/* ==============================
   Glow alrededor de TODAS las imágenes
============================== */
img {
    border-radius: 15px;
    border: 3px solid #00ffff;
    box-shadow: 0 0 20px #00ffff;
    animation: glowText 2s infinite alternate;
}

/* ==============================
   Glow en los mensajes (info, warning, etc.)
============================== */
div[data-testid="stAlert"] {
    border: 2px solid #00ffff;
    border-radius: 12px;
    box-shadow: 0 0 15px #00ffff;
    animation: glowText 2s infinite alternate;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# TITULO
# ==============================
st.title("⚡ Calculadora Eléctrica - Ley de Ohm")
st.write("Triángulo de **Voltaje (V)**, **Corriente (I)**, **Resistencia (R)**, **Potencia (P)** y **Circuitos**")

st.divider()

# ==============================
# MOSTRAR IMAGEN PRINCIPAL
# ==============================
try:
    img = Image.open("formulas.png")
    st.image(img, caption="📌 Fórmulas eléctricas", use_container_width=True)
except:
    st.warning("⚠️ No se encontró la imagen formulas.png. Colócala en la misma carpeta del programa.")

st.divider()

# ==============================
# MENÚ PRINCIPAL
# ==============================
opcion = st.radio(
    "Seleccione qué desea calcular:",
    ["Voltaje (V)", "Corriente (I)", "Resistencia (R)", "Potencia (P)", "Circuitos (Req)"]
)

st.divider()

def convertir_a_float(valor):
    try:
        return float(valor)
    except:
        return None


# ---------------------------
# VOLTAJE
# ---------------------------
if opcion == "Voltaje (V)":
    st.subheader("📌 Fórmula: V = I * R")

    I_txt = st.text_input("Ingrese Corriente (I) en Amperios:", "")
    R_txt = st.text_input("Ingrese Resistencia (R) en Ohmios:", "")

    if st.button("Calcular Voltaje"):
        I = convertir_a_float(I_txt)
        R = convertir_a_float(R_txt)

        if I is None or R is None:
            st.error("❌ Error: Ingrese valores numéricos válidos.")
        else:
            V = I * R
            st.success(f"✅ Voltaje (V) = {V:.2f} Volts")


# ---------------------------
# CORRIENTE
# ---------------------------
elif opcion == "Corriente (I)":
    st.subheader("📌 Fórmula: I = V / R")

    V_txt = st.text_input("Ingrese Voltaje (V) en Volts:", "")
    R_txt = st.text_input("Ingrese Resistencia (R) en Ohmios:", "")

    if st.button("Calcular Corriente"):
        V = convertir_a_float(V_txt)
        R = convertir_a_float(R_txt)

        if V is None or R is None:
            st.error("❌ Error: Ingrese valores numéricos válidos.")
        elif R == 0:
            st.error("❌ Error: La resistencia no puede ser 0.")
        else:
            I = V / R
            st.success(f"✅ Corriente (I) = {I:.2f} Amperios")


# ---------------------------
# RESISTENCIA
# ---------------------------
elif opcion == "Resistencia (R)":
    st.subheader("📌 Fórmula: R = V / I")

    V_txt = st.text_input("Ingrese Voltaje (V) en Volts:", "")
    I_txt = st.text_input("Ingrese Corriente (I) en Amperios:", "")

    if st.button("Calcular Resistencia"):
        V = convertir_a_float(V_txt)
        I = convertir_a_float(I_txt)

        if V is None or I is None:
            st.error("❌ Error: Ingrese valores numéricos válidos.")
        elif I == 0:
            st.error("❌ Error: La corriente no puede ser 0.")
        else:
            R = V / I
            st.success(f"✅ Resistencia (R) = {R:.2f} Ohmios")


# ---------------------------
# POTENCIA
# ---------------------------
elif opcion == "Potencia (P)":
    st.subheader("📌 Fórmula: P = V * I")

    V_txt = st.text_input("Ingrese Voltaje (V) en Volts:", "")
    I_txt = st.text_input("Ingrese Corriente (I) en Amperios:", "")

    if st.button("Calcular Potencia"):
        V = convertir_a_float(V_txt)
        I = convertir_a_float(I_txt)

        if V is None or I is None:
            st.error("❌ Error: Ingrese valores numéricos válidos.")
        else:
            P = V * I
            st.success(f"✅ Potencia (P) = {P:.2f} Watts")


# ---------------------------
# CIRCUITOS
# ---------------------------
elif opcion == "Circuitos (Req)":
    st.subheader("⚡ Cálculo de Resistencia Equivalente (Req)")

    tipo = st.radio(
        "Seleccione el tipo de circuito:",
        ["Serie", "Paralelo", "Mixto (R1 || R2) + R3"]
    )

    st.divider()

    # Mostrar imagen dependiendo del circuito seleccionado
    try:
        if tipo == "Serie":
            img = Image.open("circuitosserie.jpg")
            st.image(img, caption="📌 Circuito en Serie", use_container_width=True)

        elif tipo == "Paralelo":
            img = Image.open("circuitosparalelo.jpg")
            st.image(img, caption="📌 Circuito en Paralelo", use_container_width=True)

        elif tipo == "Mixto (R1 || R2) + R3":
            img = Image.open("circuitosmixto.jpg")
            st.image(img, caption="📌 Circuito Mixto", use_container_width=True)

    except:
        st.warning("⚠️ No se encontró la imagen del circuito. Verifique que exista en la carpeta del programa.")

    st.divider()

    # ---------------------------
    # SERIE
    # ---------------------------
    if tipo == "Serie":
        st.write("📌 Fórmula: Req = R1 + R2 + R3")

        R1_txt = st.text_input("Ingrese R1 (Ω):", "")
        R2_txt = st.text_input("Ingrese R2 (Ω):", "")
        R3_txt = st.text_input("Ingrese R3 (Ω):", "")

        if st.button("Calcular Req Serie"):
            R1 = convertir_a_float(R1_txt)
            R2 = convertir_a_float(R2_txt)
            R3 = convertir_a_float(R3_txt)

            if R1 is None or R2 is None or R3 is None:
                st.error("❌ Error: Ingrese valores numéricos válidos.")
            else:
                Req = R1 + R2 + R3
                st.success(f"✅ Resistencia equivalente (Serie) = {Req:.2f} Ω")

    # ---------------------------
    # PARALELO
    # ---------------------------
    elif tipo == "Paralelo":
        st.write("📌 Fórmula: 1/Req = 1/R1 + 1/R2 + 1/R3")

        R1_txt = st.text_input("Ingrese R1 (Ω):", "")
        R2_txt = st.text_input("Ingrese R2 (Ω):", "")
        R3_txt = st.text_input("Ingrese R3 (Ω):", "")

        if st.button("Calcular Req Paralelo"):
            R1 = convertir_a_float(R1_txt)
            R2 = convertir_a_float(R2_txt)
            R3 = convertir_a_float(R3_txt)

            if R1 is None or R2 is None or R3 is None:
                st.error("❌ Error: Ingrese valores numéricos válidos.")
            elif R1 == 0 or R2 == 0 or R3 == 0:
                st.error("❌ Error: Ninguna resistencia puede ser 0.")
            else:
                Req = 1 / ((1 / R1) + (1 / R2) + (1 / R3))
                st.success(f"✅ Resistencia equivalente (Paralelo) = {Req:.2f} Ω")

    # ---------------------------
    # MIXTO
    # ---------------------------
    elif tipo == "Mixto (R1 || R2) + R3":
        st.write("📌 Fórmula: Req = (R1*R2)/(R1+R2) + R3")

        R1_txt = st.text_input("Ingrese R1 (Ω):", "")
        R2_txt = st.text_input("Ingrese R2 (Ω):", "")
        R3_txt = st.text_input("Ingrese R3 (Ω):", "")

        if st.button("Calcular Req Mixto"):
            R1 = convertir_a_float(R1_txt)
            R2 = convertir_a_float(R2_txt)
            R3 = convertir_a_float(R3_txt)

            if R1 is None or R2 is None or R3 is None:
                st.error("❌ Error: Ingrese valores numéricos válidos.")
            elif (R1 + R2) == 0:
                st.error("❌ Error: R1 + R2 no puede ser 0.")
            else:
                paralelo = (R1 * R2) / (R1 + R2)
                Req = paralelo + R3
                st.success(f"✅ Resistencia equivalente (Mixto) = {Req:.2f} Ω")
