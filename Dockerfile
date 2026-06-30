Dockerfile

# Étape 1 : Image de base légère
FROM python:3.13-slim

# Étape 2 : Définition du répertoire de travail
WORKDIR /app

# Étape 3 : Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Étape 4 : Copie du code source
COPY app.py .

# Étape 5 : Sécurisation (on évite de tourner en root)
RUN useradd -m appuser && chown -R appuser /app
USER appuser

# Étape 6 : Exposition du port par défaut de Streamlit
EXPOSE 8501

# Étape 7 : Commande de lancement
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]