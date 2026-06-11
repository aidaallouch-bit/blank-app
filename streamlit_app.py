import streamlit as st

# 1. CONFIGURATION DE LA PAGE
st.set_page_config(
    page_title="ADATO",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. DESIGN PREMIUM (Injections CSS pour la barre latérale et la grille)
st.markdown("""
<style>
    /* Fond global de l'application */
    .stApp { 
        background-color: #0B1D3A; 
        color: #FFFFFF; 
    }
    
    /* Titre Principal et Slogan */
    .header-container {
        text-align: center;
        padding-top: 5px;
        margin-top: 10px;
    }
    .main-logo {
        font-size: 4.2em;
        font-weight: 800;
        color: #D4AF37 !important;
        letter-spacing: 3px;
        margin: 0;
    }
    .slogan {
        text-align: center; 
        color: #D4AF37; 
        font-style: italic; 
        font-size: 1.4em; 
        font-weight: 400;
        margin-top: 5px;
        margin-bottom: 20px;
    }
    .welcome-msg {
        text-align: center;
        font-size: 1.6em;
        color: #FFFFFF !important;
        margin-top: 15px;
        margin-bottom: 25px;
        font-weight: 300;
    }

    /* BARRE LATÉRALE - DESIGN SÉCURISÉ */
    [data-testid="stSidebar"] {
        background-color: #061327;
        border-right: 1px solid rgba(212, 175, 55, 0.2);
    }
    
    /* Bouton Doré Spécial : Créer une publication */
    .btn-publication {
        display: block;
        width: 100%;
        text-align: center;
        background-color: transparent;
        color: #D4AF37 !important;
        border: 2px solid #D4AF37;
        border-radius: 6px;
        padding: 10px;
        font-weight: 700;
        text-decoration: none;
        margin-top: 15px;
        margin-bottom: 25px;
        transition: all 0.3s ease;
    }
    .btn-publication:hover {
        background-color: rgba(212, 175, 55, 0.1);
        box-shadow: 0 0 10px rgba(212, 175, 55, 0.2);
    }

    /* Intertitres de la barre latérale */
    .sidebar-section-title {
        color: #8A99AD !important;
        font-size: 1.1em;
        font-weight: 600;
        margin-top: 20px;
        margin-bottom: 8px;
        display: block;
    }

    /* GRILLE HTML PUR (Sans aucun rectangle blanc parasite) */
    .premium-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 25px;
        padding: 10px 0;
    }
    @media (max-width: 900px) {
        .premium-grid { grid-template-columns: repeat(1, 1fr); }
    }

    /* TUILE DE PORTAIL UNIQUE COMPLÈTE */
    .premium-card {
        border: 1px solid rgba(212, 175, 55, 0.2);
        background: rgba(255, 255, 255, 0.03);
        border-radius: 8px;
        padding: 40px 20px;
        text-align: center;
        transition: all 0.3s ease;
        text-decoration: none !important;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 220px;
        cursor: pointer;
    }
    .premium-card:hover {
        border: 1px solid #D4AF37;
        background: rgba(212, 175, 55, 0.06);
        transform: translateY(-3px);
    }
    .card-icon {
        font-size: 2.6em;
        color: #D4AF37;
        margin-bottom: 12px;
    }
    .premium-card h3 {
        color: #FFFFFF !important;
        font-size: 1.45em !important;
        font-weight: 700 !important;
        letter-spacing: 1px;
        margin: 0 0 10px 0 !important;
        text-transform: uppercase;
    }
    .premium-card p {
        color: #A0AAB5 !important;
        font-size: 1.05em !important;
        line-height: 1.4 !important;
        margin: 0 !important;
    }

    /* Bandeau utilisateur supérieur */
    .user-top-bar {
        background-color: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 8px;
        padding: 12px 20px;
        margin-bottom: 25px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
</style>
""", unsafe_allow_html=True)

# 3. BASE DE DONNÉES DES 9 PORTAILS
portails = [
    {"titre": "Business", "desc": "Réseautage et opportunités d'affaires.", "icon": "💼", "key": "Business"},
    {"titre": "Carrières", "desc": "Emplois & Stages consolidés.", "icon": "🎓", "key": "Carrieres"},
    {"titre": "Événements", "desc": "Webinaires et ateliers exclusifs.", "icon": "📅", "key": "Evenements"},
    {"titre": "R&D", "desc": "Innovation et projets d'avenir.", "icon": "🔬", "key": "RD"},
    {"titre": "Actualités", "desc": "Flux d'informations sectorielles.", "icon": "📰", "key": "Actualites"},
    {"titre": "Divertissements", "desc": "Espace de déconnexion constructive.", "icon": "♟️", "key": "Divertissements"},
    {"titre": "Juridique", "desc": "Veille réglementaire et conformité.", "icon": "⚖️", "key": "Juridique"},
    {"titre": "Sagesse", "desc": "Philosophie, réflexion et gouvernance.", "icon": "📖", "key": "Sagesse"},
    {"titre": "Achèvements", "desc": "Célébration des succès.", "icon": "🏅", "key": "Achevements"}
]

# 4. RESTAURATION DE LA BARRE LATÉRALE COMPLETE (OPTIONS & NAVIGATION)
with st.sidebar:
    st.markdown("<h2 style='color: #D4AF37; text-align: center; font-weight: 700;'>👑 Espace ADATO</h2>", unsafe_allow_html=True)
    st.write("---")
    
    # Section Langue
    st.markdown("<span class='sidebar-section-title'>🌐 Configuration de la langue</span>", unsafe_allow_html=True)
    langue = st.selectbox("", ["Français", "العربية", "English"], label_visibility="collapsed")
    
    # Section Communauté & Bouton de publication
    st.markdown("<span class='sidebar-section-title'>👥 Communauté</span>", unsafe_allow_html=True)
    st.markdown('<a href="?action=create" target="_self" class="btn-publication">🗎 Créer une publication</a>', unsafe_allow_html=True)
    
    # Section Format Visuel
    st.markdown("<span class='sidebar-section-title'>⚙️ Format visuel</span>", unsafe_allow_html=True)
    mode_affichage = st.radio(
        "",
        ["Mode 9 Portails (Grille 3x3)", "Navigation Globale (Style LinkedIn)"],
        label_visibility="collapsed"
    )
    
    # Section Navigation Initiale
    st.markdown("<span class='sidebar-section-title'>🧭 Navigation</span>", unsafe_allow_html=True)
    menu_sidebar = st.radio(
        "",
        ["🏠 Accueil Principal", "🤖 Assistant IA ADATO", "❓ Centre d'Aide & Support"],
        label_visibility="collapsed"
    )

# 5. SYSTÈME DE ROUTING ET INITIALISATION DE SESSION
if "page" not in st.session_state:
    st.session_state.page = "Accueil"

# Traitement des paramètres d'URL (clics sur la Grille et les Boutons)
query_params = st.query_params
if "portal" in query_params:
    st.session_state.page = query_params["portal"]
    st.query_params.clear()
    st.rerun()
elif "action" in query_params:
    st.session_state.page = "Creation"
    st.query_params.clear()
    st.rerun()

# Synchronisation stricte de la Barre Latérale
if menu_sidebar == "🤖 Assistant IA ADATO":
    st.session_state.page = "IA"
elif menu_sidebar == "❓ Centre d'Aide & Support":
    st.session_state.page = "Aide"
elif menu_sidebar == "🏠 Accueil Principal" and st.session_state.page in ["IA", "Aide", "Creation"]:
    st.session_state.page = "Accueil"


# --- 6. LOGIQUE ET RE-RENDU DES INTERFACES ---

# ESPACE DE CRÉATION DE PUBLICATION
if st.session_state.page == "Creation":
    st.markdown("<h1 style='color:#D4AF37;'>📝 Créer une nouvelle publication</h1>", unsafe_allow_html=True)
    st.write("---")
    st.text_area("Contenu de votre publication philosophique ou sectorielle...", height=150)
    if st.button("Publish / Partager"):
        st.success("Publication partagée avec succès dans votre réseau.")
    if st.button("🔙 Retourner à la grille"):
        st.session_state.page = "Accueil"
        st.rerun()

# SERVICES ASSISTANT IA
elif st.session_state.page == "IA":
    st.markdown("<h1 style='color:#D4AF37;'>🤖 Assistant IA ADATO</h1>", unsafe_allow_html=True)
    st.write("---")
    st.chat_input("Posez votre question complexe de gouvernance ou de stratégie...")
    if st.button("🔙 Revenir à l'accueil"):
        st.session_state.page = "Accueil"
        st.rerun()

# SERVICES SUPPORT
elif st.session_state.page == "Aide":
    st.markdown("<h1 style='color:#D4AF37;'>❓ Centre d'Aide & Support</h1>", unsafe_allow_html=True)
    st.write("---")
    st.info("Besoin d'assistance concernant l'utilisation de vos portails ?")
    if st.button("🔙 Revenir à l'accueil"):
        st.session_state.page = "Accueil"
        st.rerun()

# PAGES INTERNES DES 9 PORTAILS
elif st.session_state.page != "Accueil":
    st.markdown(f"<h1 style='color:#D4AF37;'>🏛️ Espace {st.session_state.page}</h1>", unsafe_allow_html=True)
    st.write("---")
    st.info(f"Bienvenue dans l'espace {st.session_state.page}. Les flux d'informations se synchronisent.")
    if st.button("🔙 Quitter le module et revenir à la Grille"):
        st.session_state.page = "Accueil"
        st.rerun()

# MODULE DE L'ACCUEIL DASHBOARD CENTRAL
else:
    # BANDEAU DE PROFIL PREMIUM EN HAUT
    st.markdown("""
        <div class="user-top-bar">
            <span style="font-weight: 600; color: #FFFFFF;">👤 Profil : <span style="color: #D4AF37;">Aiyda Allouch</span></span>
            <span style="color: #2ECC71; font-size: 0.95em; font-weight: 500;">● Premium Actif</span>
        </div>
    """, unsafe_allow_html=True)

    # ONGLETS SOCIAUX INTERACTIFS
    onglet_social = st.tabs(["🌐 Mon Réseau / Amis", "💬 Messages Privés", "📨 Invitations"])
    with onglet_social[0]: 
        st.markdown("**Membres connectés à votre réseau :** Retrouvez ici vos cercles d'échanges et vos contacts.")
    with onglet_social[1]: 
        st.write("✉️ Messagerie privée haut de gamme — Aucun spam.")
    with onglet_social[2]: 
        st.write("📥 Aucune demande en attente.")
    
    st.write("---")

    # BRANDING CENTRAL
    st.markdown("""
        <div class="header-container">
            <h1 class="main-logo">👑 ADATO</h1>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("<p class='slogan'>Zéro pollution, navigue tranquillement...</p>", unsafe_allow_html=True)
    st.write("---")
    
    st.markdown("<p class='welcome-msg'>Bienvenue dans votre espace : explorez vos 9 portails</p>", unsafe_allow_html=True)

    # RE-RENDU ADAPTATIF DU PORTAL EN FONCTION DU MODE SÉLECTIONNÉ
    if mode_affichage == "Navigation Globale (Style LinkedIn)":
        for p in portails:
            col_txt, col_btn = st.columns([8, 2])
            with col_txt:
                st.markdown(f"**{p['titre']}** — <span style='color: #8A99AD;'>{p['desc']}</span>", unsafe_allow_html=True)
            with col_btn:
                if st.button(f"Ouvrir", key=f"global_{p['key']}"):
                    st.session_state.page = p['key']
                    st.rerun()
            st.write("<hr style='margin: 5px 0; opacity: 0.1;' />", unsafe_allow_html=True)
            
    else:
        # INJECTION SECURISEE DE LA GRILLE PREMIUM (Pas de chaînes interpolées risquées)
        grid_html = '<div class="premium-grid">'
        for p in portails:
            grid_html += (
                '<a class="premium-card" href="?portal={key}" target="_self">'
                '<div class="card-icon">{icon}</div>'
                '<h3>{titre}</h3>'
                '<p>{desc}</p>'
                '</a>'
            ).format(key=p['key'], icon=p['icon'], titre=p['titre'], desc=p['desc'])
        grid_html += '</div>'
        
        st.markdown(grid_html, unsafe_allow_html=True)