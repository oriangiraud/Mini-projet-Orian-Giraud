FROM python:3.11-slim

# Installer mysql client + outils
RUN apt-get update && apt-get install -y \
    default-mysql-client \
    bash \
    && rm -rf /var/lib/apt/lists/*

# Créer le dossier de l’application
WORKDIR /app

# Copier le requirements
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code
COPY src/ src/
COPY scripts/ scripts/
COPY data/ data/
COPY output/ output/

# Rendre les scripts exécutables
RUN chmod +x scripts/*.sh

CMD ["bash"]