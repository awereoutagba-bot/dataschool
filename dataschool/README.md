# 📊 DataSchool — Freelance Data & Dev

Application Streamlit pour présenter votre activité freelance data/dev auprès des écoles.

## 📁 Structure du projet

```
dataschool/
├── app.py                        ← Page d'accueil
├── requirements.txt              ← Dépendances Python
├── .streamlit/
│   └── config.toml               ← Thème et configuration
└── pages/
    ├── 1_🛠️_Services.py          ← Vos services
    ├── 2_📊_Dashboard_Démo.py    ← Demo interactive
    ├── 3_💰_Tarifs.py            ← Grille tarifaire
    └── 4_📩_Contact.py           ← Formulaire de contact
```

## 🚀 Lancer en local

### 1. Installer Python (si pas déjà fait)
Télécharger sur https://www.python.org/downloads/

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Lancer l'application
```bash
streamlit run app.py
```

L'app s'ouvre automatiquement sur http://localhost:8501

---

## 🌐 Mettre en ligne GRATUITEMENT sur Streamlit Cloud

### Étape 1 — Créer un compte GitHub
- Aller sur https://github.com
- Créer un compte gratuit

### Étape 2 — Créer un dépôt GitHub
1. Cliquer sur "New repository"
2. Nom : `dataschool` (ou autre)
3. Choisir **Public**
4. Cliquer "Create repository"

### Étape 3 — Uploader les fichiers
Depuis la page du dépôt GitHub :
1. Cliquer "uploading an existing file"
2. Glisser-déposer TOUS les fichiers du projet (respecter la structure)
3. Cliquer "Commit changes"

> ⚠️ Important : Le dossier `pages/` doit être uploadé avec ses fichiers.

### Étape 4 — Déployer sur Streamlit Cloud
1. Aller sur https://share.streamlit.io
2. Se connecter avec GitHub
3. Cliquer "New app"
4. Sélectionner votre dépôt `dataschool`
5. Main file path : `app.py`
6. Cliquer "Deploy!"

✅ Votre app sera en ligne en 2–3 minutes à une URL du type :
`https://votre-username-dataschool-app-xxxx.streamlit.app`

---

## ✏️ Personnalisation

### Changer vos coordonnées (Contact)
Dans `pages/4_📩_Contact.py`, modifier :
- `votre@email.com` → votre vrai email
- `+229 XX XX XX XX` → votre numéro
- `wa_number = "22900000000"` → votre numéro WhatsApp sans le +

### Changer les tarifs
Dans `pages/3_💰_Tarifs.py`, modifier les valeurs dans la liste `plans`.

### Changer les couleurs
Dans `.streamlit/config.toml`, modifier les couleurs hex.

---

## 💡 Aide

Des questions ? Consultez la documentation Streamlit :
https://docs.streamlit.io
