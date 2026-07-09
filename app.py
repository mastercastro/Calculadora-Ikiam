# -*- coding: utf-8 -*-
"""
IKIAM - Laboratorio de Construcción Matemática Interactiva
Versión v5.2: Soporte para logaritmos y visualización de resultados numéricos fijos
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
import requests
import re

# Configuración de diseño expandido de la página web
st.set_page_config(page_title="IKIAM Math Lab", layout="wide", initial_sidebar_state="expanded")

# Enlace certificado de tu base de datos en la nube
URL_WEB_APP = "https://script.google.com/macros/s/AKfycbwcd3ojs5r4r857KmRdPGzLLm_rflaNIF207GruUmIngC9cf4sddlCdkWQGXKXcdpc/exec"

# Inicializar variable global de sesión para la pizarra
if 'ecuacion' not in st.session_state:
    st.session_state.ecuacion = ""

# --- DISEÑO ESTÉTICO PERSONALIZADO (Estilo Dark Mode de PyQt5) ---
st.markdown("""
    <style>
    .main { background-color: #0d0d0d; color: white; }
    h1 { color: #e67e22 !important; font-family: 'Arial'; font-weight: bold; margin-bottom: 0px;}
    .subtitulo { color: #888888; font-size: 13px; margin-bottom: 20px; }
    .stButton>button { width: 100%; background-color: #1e1e1e; color: #e67e22; border: 1px solid #333333; border-radius: 4px; padding: 6px; font-weight: bold; }
    .stButton>button:hover { border: 1px solid #e67e22; color: white; background-color: #e67e22; }
    div[data-baseweb="input"] { background-color: #161616 !important; }
    input { color: white !important; }
    .box-guia { background-color: #111a24; padding: 15px; border-left: 4px solid #3498db; border-radius: 4px; margin-bottom: 15px; }
    .box-resultado { background-color: #112417; padding: 10px; border-radius: 4px; border: 1px solid #2ecc71; text-align: center; margin-top: 10px; }
    </style>
""", unsafe_allow_html=True)

# Encabezado Principal de la Pizarra
st.markdown("<h1>CONSTRUCTOR MATEMÁTICO INTERACTIVO 3D</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitulo'>Fase de diseño guiado pre-graficado - Módulo de Nube Sincronizado</div>", unsafe_allow_html=True)

# Layout de distribución en tres bloques: Guía, Teclado, y Gráfico/Envío
col_guia, col_izquierda, col_derecha = st.columns([3, 5, 4])

# =====================================================================
# COLUMNA 1: PANTALLA DE GUÍA DEL ESTUDIANTE
# =====================================================================
with col_guia:
    st.markdown("<p style='color: #3498db; font-weight: bold; margin-bottom:5px;'>📋 GUÍA RÁPIDA DE DISEÑO:</p>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='box-guia'>
        <b style='color: #3498db;'>Construye relieves usando:</b><br><br>
        • <b>Planos o Constantes:</b><br><code style='color:#e67e22;'>7 / 1</code> o <code style='color:#e67e22;'>log(10)</code><br><br>
        • <b>Cuenca parabólica:</b><br><code style='color:#e67e22;'>x**2 + y**2</code><br><br>
        • <b>Fracciones Dinámicas:</b><br><code style='color:#e67e22;'>7 / (x**2 + y**2 + 1)</code><br><br>
        • <b>Ondas Combinadas:</b><br><code style='color:#e67e22;'>sin(x) + log(abs(y)+1)</code>
    </div>
    """, unsafe_allow_html=True)
    
    st.info("⚠️ NOTA: El sistema ahora tolera divisiones, logaritmos y constantes puras. Si el asistente marca advertencia, revisa que los paréntesis estén correctamente cerrados.")

# =====================================================================
# COLUMNA 2: PIZARRA DE COMANDOS, OPERADORES Y NÚMEROS
# =====================================================================
with col_izquierda:
    st.markdown("<p style='color: #e67e22; font-weight: bold; margin-bottom:2px;'>TU FUNCIÓN EN DESARROLLO:</p>", unsafe_allow_html=True)
    
    # Formateo visual estricto de la función matemática
    ecuacion_visual = st.session_state.ecuacion.replace('**', '^').replace('*', '·').replace('sqrt', '√').replace(' / ', ' ÷ ').replace('log', 'ln')
    st.markdown(f"<h2 style='text-align: center; background-color: #161616; padding: 18px; border-radius: 6px; border: 1px dashed #e67e22; color: #2ecc71; font-family: \"Cambria Math\";'>f(x, y) = {ecuacion_visual if ecuacion_visual else ''}</h2>", unsafe_allow_html=True)
    
    # Subdivisiones internas para organizar los botones lado a lado
    col_op, col_num = st.columns([5, 4])
    
    with col_op:
        st.markdown("<p style='color: #888888; font-size: 11px; font-weight: bold; margin-bottom:5px;'>OPERADORES Y FUNCIONES:</p>", unsafe_allow_html=True)
        
        o1, o2, o3 = st.columns(3)
        with o1: 
            if st.button("X", key="w_x"): st.session_state.ecuacion += "x"; st.rerun()
        with o2: 
            if st.button("Y", key="w_y"): st.session_state.ecuacion += "y"; st.rerun()
        with o3: 
            if st.button("+", key="w_plus"): st.session_state.ecuacion += " + "; st.rerun()
            
        o1, o2, o3 = st.columns(3)
        with o1: 
            if st.button("-", key="w_minus"): st.session_state.ecuacion += " - "; st.rerun()
        with o2: 
            if st.button("·", key="w_mult"): st.session_state.ecuacion += "*"; st.rerun()
        with o3: 
            if st.button("÷", key="w_div"): st.session_state.ecuacion += " / "; st.rerun()
            
        o1, o2, o3 = st.columns(3)
        with o1: 
            if st.button("^", key="w_pow"): st.session_state.ecuacion += "**"; st.rerun()
        with o2: 
            if st.button("sqrt", key="w_sq"): st.session_state.ecuacion += "sqrt("; st.rerun()
        with o3: 
            if st.button("exp", key="w_ex"): st.session_state.ecuacion += "exp("; st.rerun()
            
        o1, o2, o3 = st.columns(3)
        with o1: 
            if st.button("sin", key="w_sn"): st.session_state.ecuacion += "sin("; st.rerun()
        with o2:
            if st.button("cos", key="w_cs"): st.session_state.ecuacion += "cos("; st.rerun()
        with o3: 
            if st.button("abs", key="w_abs"): st.session_state.ecuacion += "abs("; st.rerun()

        # Fila de soporte para Paréntesis y el nuevo Logaritmo
        o1, o2, o3 = st.columns(3)
        with o1:
            if st.button("log", key="w_log"): st.session_state.ecuacion += "log("; st.rerun()
        with o2:
            if st.button("(", key="w_p1"): st.session_state.ecuacion += "("; st.rerun()
        with o3:
            if st.button(")", key="w_p2"): st.session_state.ecuacion += ")"; st.rerun()

    with col_num:
        st.markdown("<p style='color: #888888; font-size: 11px; font-weight: bold; margin-bottom:5px;'>COEFICIENTES NUMÉRICOS:</p>", unsafe_allow_html=True)
        
        n1, n2, n3 = st.columns(3)
        if n1.button("7", key="num7"): st.session_state.ecuacion += "7"; st.rerun()
        if n2.button("8", key="num8"): st.session_state.ecuacion += "8"; st.rerun()
        if n3.button("9", key="num9"): st.session_state.ecuacion += "9"; st.rerun()
        
        n1, n2, n3 = st.columns(3)
        if n1.button("4", key="num4"): st.session_state.ecuacion += "4"; st.rerun()
        if n2.button("5", key="num5"): st.session_state.ecuacion += "5"; st.rerun()
        if n3.button("6", key="num6"): st.session_state.ecuacion += "6"; st.rerun()
        
        n1, n2, n3 = st.columns(3)
        if n1.button("1", key="num1"): st.session_state.ecuacion += "1"; st.rerun()
        if n2.button("2", key="num2"): st.session_state.ecuacion += "2"; st.rerun()
        if n3.button("3", key="num3"): st.session_state.ecuacion += "3"; st.rerun()
        
        n1, n2, n3 = st.columns(3)
        if n1.button("0", key="num0"): st.session_state.ecuacion += "0"; st.rerun()
        if n2.button(".", key="num_dot"): st.session_state.ecuacion += "."; st.rerun()
        if n3.button("🗑️", key="num_back"): 
            st.session_state.ecuacion = st.session_state.ecuacion[:-1]
            st.rerun()
            
    st.markdown("---")
    if st.button("🔄 RESETEAR TODA LA PIZARRA", key="piz_clear"):
        st.session_state.ecuacion = ""
        st.rerun()

# =====================================================================
# COLUMNA 3: ASISTENTE COGNITIVO CON LOGICA DE FLUJO DESACOPLADA
# =====================================================================
with col_derecha:
    st.markdown("<p style='color: #2ecc71; font-weight: bold; margin-bottom:2px;'>🤖 ASISTENTE COGNITIVO IKIAM:</p>", unsafe_allow_html=True)
    
    correo = st.text_input("CORREO INSTITUCIONAL:", placeholder="usuario@ikiam.edu.ec", key="user_mail")
    eq_actual = st.session_state.ecuacion.strip()
    
    permitir_envio = False
    matematicas_validas = False
    resultado_operacion_texto = "---"
    
    if eq_actual:
        # FASE 1: Validación estrictamente matemática
        try:
            x_vals = np.linspace(-5, 5, 45)
            y_vals = np.linspace(-5, 5, 45)
            X, Y = np.meshgrid(x_vals, y_vals)
            
            with np.errstate(divide='ignore', invalid='ignore'):
                safe_dict = {
                    'x': X, 'y': Y,
                    'sin': np.sin, 'cos': np.cos,
                    'sqrt': np.sqrt, 'exp': np.exp, 'abs': np.abs,
                    'log': np.log  # Registro del logaritmo natural de numpy
                }
                
                Z_eval = eval(eq_actual, {"__builtins__": None}, safe_dict)
                
                if isinstance(Z_eval, (int, float, np.number)) or (isinstance(Z_eval, np.ndarray) and Z_eval.shape == ()):
                    valor_constante = float(Z_eval)
                    # Control de errores analíticos por si meten log(0) o números negativos en constantes fijas
                    if np.isnan(valor_constante) or np.isinf(valor_constante):
                        valor_constante = 0.0
                    Z = np.full_like(X, valor_constante)
                    resultado_operacion_texto = f"{valor_constante:.4f}"
                else:
                    Z = np.nan_to_num(Z_eval, nan=0.0, posinf=10.0, neginf=-10.0)
                    resultado_operacion_texto = "Superficie Variable"
            
            matematicas_validas = True
            permitir_envio = True
        except Exception as e:
            st.error("❌ Alerta algebraica: La estructura está incompleta o tiene errores de sintaxis (ej. paréntesis abiertos).")
            matematicas_validas = False
            permitir_envio = False
            resultado_operacion_texto = "Error de Entrada"
            
        # FASE 2: Renderizado gráfico independiente (si la matemática pasó la prueba)
        if matematicas_validas:
            st.success("✅ ¡Estructura matemática válida! Lista para graficar y transmitir.")
            try:
                fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
                fig.update_layout(
                    margin=dict(l=0, r=0, b=0, t=0),
                    height=320,
                    scene=dict(
                        xaxis_title='X', yaxis_title='Y', zaxis_title='Z',
                        backgroundColor="rgb(13, 13, 13)"
                    ),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
            except Exception as e_graph:
                st.warning("⚠️ Nota: Estructura válida, pero ocurrió un retraso visual al renderizar el 3D.")
    else:
        st.info("💡 Diseña tu relieve topográfico usando la pizarra de comandos.")

    # MOSTRAR EL RESULTADO DE LA OPERACIÓN EN LA PARTE INFERIOR
    st.markdown("<p style='color: #2ecc71; font-weight: bold; margin-bottom: 2px; font-size:11px;'>RESULTADO DE OPERACIÓN (Z):</p>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='box-resultado'>
        <b style='color: #2ecc71; font-family: "Consolas"; font-size: 15px;'>{resultado_operacion_texto}</b>
    </div>
    """, unsafe_allow_html=True)

    # SISTEMA DE TRANSMISIÓN DE DATOS A LA CLOUD
    st.markdown("---")
    
    if permitir_envio:
        btn_validar = st.button("🎯 TRANSMITIR Y GUARDAR AVANCE EN LA CLOUD", key="btn_validate_cloud")
        if btn_validar:
            if not re.match(r"^[a-zA-Z0-9._%+-]+@ikiam\.edu\.ec$", correo):
                st.error("❌ Acceso denegado: Introduce un correo institucional válido.")
            else:
                payload = {'correo': correo, 'visual': f"f(x,y) = {ecuacion_visual}", 'spyder': eq_actual}
                with st.spinner("Estableciendo conexión con el servidor Google Sheets..."):
                    try:
                        res = requests.post(URL_WEB_APP, data=payload, timeout=10)
                        if "ÉXITO" in res.text:
                            st.success("🎉 ¡Excelente! Los datos se han registrado correctamente en la nube.")
                            st.balloons()
                            st.session_state.ecuacion = ""
                            st.rerun()
                        else:
                            st.error("Error devuelto por el servidor de Google.")
                    except Exception as err:
                        st.error(f"Fallo de interconexión: {err}")
    else:
        st.warning("🔒 El botón de guardado en la nube se activará cuando la función sea válida.")
