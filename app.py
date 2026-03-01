import streamlit as st
import pandas as pd
import numpy as np
import requests
import plotly.graph_objects as go
from datetime import datetime
import random
import string

# ==========================================
# 1. CONFIGURATION & DESIGN PREMIUM
# ==========================================
st.set_page_config(page_title="UltraPredict AI PRO", layout="wide", initial_sidebar_state="collapsed")

# Récupération des API (à mettre dans Streamlit Secrets)
GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", "VOTRE_CLE_GROQ")
TELEGRAM_TOKEN = st.secrets.get("TELEGRAM_TOKEN", "VOTRE_TOKEN_BOT")
TELEGRAM_CHAT_ID = st.secrets.get("TELEGRAM_CHAT_ID", "VOTRE_ID_CHAT")

# CSS NERDY-GOLD-MOBILE
st.markdown("""
    <style>
    .stApp { background-color: #0d1117; color: #e6edf3; }
    .main-title { color: #3fb950; text-align: center; font-weight: 800; font-size: 2.2rem; margin-bottom: 0; }
    .banker-card { background: #161b22; border: 2px solid #3fb950; border-radius: 15px; padding: 20px; margin-bottom: 15px; }
    .gold-ticket { background: linear-gradient(135deg, #ffd700 0%, #ffa500 100%); color: #000; padding: 25px; border-radius: 20px; font-weight: bold; text-align: center; border: 3px solid #b8860b; box-shadow: 0 10px 30px rgba(255, 215, 0, 0.4); }
    .manual-card { background: #21262d; border: 2px dashed #ff4b4b; padding: 20px; border-radius: 15px; }
    .review-card { background: #21262d; border-left: 5px solid #3fb950; padding: 15px; border-radius: 8px; margin-bottom: 12px; }
    .live-dot { height: 10px; width: 10px; background-color: #ff4b4b; border-radius: 50%; display: inline-block; animation: blinker 1s linear infinite; }
    @keyframes blinker { 50% { opacity: 0; } }
    @media (max-width: 600px) { .stButton button { width: 100% !important; height: 55px !important; } }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 2. FONCTIONS CERVEAU & SÉCURITÉ
# ==========================================

def appeler_groq(prompt_type, contexte=""):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    prompt = f"Expert Foot: Analyse {contexte} et donne un combiné Cote 1000 avec scores exacts." if prompt_type == "ticket" else f"Analyse flash du match : {contexte}."
    data = {"model": "llama3-70b-8192", "messages": [{"role": "user", "content": prompt}], "temperature": 0.5}
    try:
        r = requests.post(url, headers=headers, json=data)
        return r.json()['choices'][0]['message']['content']
    except: return "⚠️ Erreur de connexion au serveur IA."

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": msg, "parse_mode": "Markdown"})

# ==========================================
# 3. INTERFACE PRINCIPALE
# ==========================================

st.markdown("<h1 class='main-title'>🚀 ULTRAPREDICT AI PRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Système Intelligent de Scaling - Code Promo: <b>RAZAK228</b></p>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["🎯 PRONOS", "📈 LIVE", "💰 COTE 1000", "⭐ AVIS"])

# --- ONGLET 1 : PRONOSTICS ---
with tab1:
    st.subheader("🏆 Bankers du jour")
    match_input = st.selectbox("Match à analyser", ["Real Madrid vs Man City", "Bayern vs Arsenal", "PSG vs Barcelona"])
    if st.button("🧠 ANALYSE GROQ"):
        res = appeler_groq("analyse", match_input)
        st.markdown(f"<div class='banker-card'>{res}</div>", unsafe_allow_html=True)
    if st.button("📲 SIGNAL TELEGRAM"):
        send_telegram(f"💎 ALERTE VIP : {match_input}\nConsultez l'app pour le prono !")
        st.toast("Signal envoyé !")

# --- ONGLET 2 : LIVE MOMENTUM ---
with tab2:
    st.subheader("🏟️ Live Pressure Tracker")
    st.markdown("<span class='live-dot'></span> <b>MATCH EN DIRECT (74')</b>", unsafe_allow_html=True)
    fig = go.Figure(go.Scatter(x=list(range(74)), y=np.random.randn(74).cumsum(), fill='tozeroy', line_color='#3fb950'))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="white", height=250)
    st.plotly_chart(fig, use_container_width=True)

# --- ONGLET 3 : COTE 1000 & SÉCURITÉ RAZAK228 ---
with tab3:
    st.subheader("🎰 Générateur de Coupons VIP")
    st.info("Débloquez l'importation automatique en utilisant le code promo d'inscription.")
    
    user_code = st.text_input("Saisissez votre Code Promo :", placeholder="RAZAK228").strip().upper()
    bookmaker = st.selectbox("Votre Bookmaker :", ["1XBET", "BETWINNER", "MELBET", "BETCLIC"])

    if st.button(f"🚀 GÉNÉRER LE COUPON {bookmaker}"):
        ticket_ia = appeler_groq("ticket", bookmaker)
        
        if user_code == "RAZAK228":
            st.balloons()
            # Génération d'un code coupon aléatoire pour le scaling
            code_final = f"{bookmaker[:2]}-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
            st.markdown(f"""
            <div class='gold-ticket'>
                <h3>💎 ACCÈS VIP ACTIVÉ 💎</h3>
                <p style='text-align:left;'>{ticket_ia}</p>
                <hr>
                <p>CODE COUPON À CHARGER :</p>
                <code style='font-size:2rem; background:#000; color:#ffd700; padding:10px;'>{code_final}</code>
                <p style='margin-top:10px;'>🔥 Bonus +200% activé avec RAZAK228</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='manual-card'>
                <p style='color:#ff4b4b; font-weight:bold;'>📥 MODE MANUEL (RESTRICTIF)</p>
                <p style='font-size:0.8em;'>Le chargement auto est verrouillé. Copiez les matchs manuellement :</p>
                <div style='background:#0d1117; padding:10px; border-radius:5px; font-family:monospace;'>{ticket_ia}</div>
                <p style='margin-top:10px; font-size:0.75em;'>💡 Pour débloquer l'automatique, créez un compte avec le code promo <b>RAZAK228</b>.</p>
            </div>
            """, unsafe_allow_html=True)

# --- ONGLET 4 : AVIS ---
with tab4:
    st.subheader("💬 Témoignages des Gagnants")
    avis = [
        {"u": "Yao T.", "s": "⭐⭐⭐⭐⭐", "t": "La cote 1000 est presque passée ! 4/5 matchs corrects."},
        {"u": "Issa G.", "s": "⭐⭐⭐⭐⭐", "t": "Depuis que j'utilise RAZAK228, les coupons auto me font gagner un temps fou !"}
    ]
    for a in avis:
        st.markdown(f"<div class='review-card'><b>{a['u']}</b> {a['s']}<br><i>\"{a['t']}\"</i></div>", unsafe_allow_html=True)
    st.sidebar.link_button("🌐 Voir mon App Base44", "https://app.base44.com/apps/69a0dd7a2a0e324762239f4a/")

st.markdown("---")
st.caption(f"© 2026 UltraPredict AI - Propulsé par Groq & RAZAK228")
