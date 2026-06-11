import streamlit as st

# 1. Configuration de la page (Titre de l'onglet et disposition large)
st.set_page_config(
    page_title="ADATO | Premium Networking",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Personnalisation du design avec votre charte graphique (Bleu Nuit et Or)
st.markdown("""
    <style>
    /* Fond de l'application en Bleu Nuit */
    .stApp {
        background-color: #0B1D3A;
        color: #FFFFFF;
    }
    
    /* Titres en Or */
    h1, h2, h3, .portal-title {
        color: #D4AF37 !important;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        font-weight: 600;
    }
    
    /* Style personnalisé pour les cartes des 9 portails */
    .portal-card {
        background-color: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 8px;
        padding: 22px;
        margin-bottom: 20px;
        text-align: center;
        transition: transform 0.2s, border-color 0.2s;