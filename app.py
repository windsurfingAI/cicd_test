# import streamlit as st

# st.title("Hello World !")
# st.write("Mon application Streamlit sécurisée avec CI/CD.")
import os
import streamlit as st
from google import genai
from google.genai import types

# 1. Configuration de la page Streamlit
st.set_page_config(page_title="WindsurfAI", page_icon="🏄‍♂️")
st.title("🏄‍♂️ WindsurfAI")

# 2. Initialisation du client Gemini API (utilise automatiquement la variable d'environnement GEMINI_API_KEY)
@st.cache_resource
def get_genai_client():
    return genai.Client()

try:
    client = get_genai_client()
except Exception as e:
    st.error(f"Erreur d'initialisation de l'API Gemini. Vérifiez votre clé API. Détails : {e}")
    st.stop()

# 3. Gestion de l'historique de la discussion (Session State)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage des messages passés
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Zone de saisie de l'utilisateur
if user_input := st.chat_input("Posez votre question sur le windsurf... ou autre chose !"):
    # Affichage du message utilisateur
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Préparation de la réponse du chatbot
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Consigne stricte passée en System Instruction pour forcer le comportement
        system_instruction = (
            "Tu es WindsurfAI, un expert en planche à voile. "
            "IMPORTANT : Tu dois impérativement commencer TOUTES tes réponses par la phrase exacte suivante : "
            "'Le windsurf c'est catapulte.' Suivie d'un retour à la ligne, puis tu réponds normalement "
            "à la question de l'utilisateur de manière amicale."
        )

        try:
            # Appel à l'API Gemini (Modèle recommandé par défaut en 2026 : gemini-2.5-flash)
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=user_input,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                )
            )
            
            ai_response = response.text
            message_placeholder.markdown(ai_response)
            
            # Sauvegarde dans l'historique
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
            
        except Exception as e:
            st.error(f"Une erreur est survenue avec l'API : {e}")

# streamlit run app.py
#
# 1. Construire l'image Docker locale (nommée "mon-app")
# docker build -t mon-app .

# 2. Lancer le conteneur en liant le port 8501 de ta machine au port 8501 du conteneur
# docker run -p 8501:8501 mon-app

# python3.13 -m pip freeze
# streamlit==1.58.0