import streamlit as st

st.title("Hello World !")
st.write("Mon application Streamlit sécurisée avec CI/CD.")

# streamlit run app.py
#
# 1. Construire l'image Docker locale (nommée "mon-app")
# docker build -t mon-app .

# 2. Lancer le conteneur en liant le port 8501 de ta machine au port 8501 du conteneur
# docker run -p 8501:8501 mon-app