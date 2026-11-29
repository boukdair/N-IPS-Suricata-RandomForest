# 🛡️ Conception d'un N-IPS Intelligent basé sur Suricata et Random Forest

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Suricata](https://img.shields.io/badge/Suricata-N--IPS%20Inline-orange)
![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green?logo=scikitlearn&logoColor=white)
![Windows Server](https://img.shields.io/badge/Active%20Directory-GPO%20%2F%20DNS%20%2F%20DHCP-0078D6?logo=windows&logoColor=white)

> **Projet de Fin d'Études (DUT — Réseaux Informatiques et Sécurité)**  
> **Établissement :** École Supérieure de Technologie de Guelmim (ESTG) — Université Ibn Zohr  
> **Réalisé par :** Aicha BOUKDAIR  
> **Encadrants :** Prof. Hamza HAMOUT (Académique) & Mr. Younes ASIMI (Stage)

---

## 📋 Présentation du Projet

Ce projet répond aux enjeux de sécurisation et d'administration du parc informatique des salles de Travaux Pratiques de l'ESTG (240 postes clients sous Windows 11). Il propose une architecture hybride combinant :

1. **Une administration centralisée** via **Windows Server 2022 (Active Directory & GPO)** pour contrôler les identités, les droits d'accès et le verrouillage des postes étudiants.
2. **Une sécurité périmétrique proactive (N-IPS)** déployée en coupure (*Inline*) sur **Ubuntu Server** avec **Suricata** (`AF_PACKET`) pour inspecter et filtrer le trafic réseau.
3. **Une couche d'Intelligence Artificielle (Machine Learning)** basée sur l'algorithme **Random Forest** (Scikit-learn), entraînée à partir des journaux de Suricata (`eve.json`) pour classifier automatiquement le trafic réseau (`normal` vs `attaque`).

---

## 🏗️ Architecture Réseau (Topologie 3 Tiers)

L'infrastructure a été modélisée et validée dans un environnement virtualisé isolé (**VMware Workstation**) divisé en trois segments réseau :

```text
[ TIER 1 : Zone Externe (VMnet2 - 192.168.20.0/24) ]
       │  Kali Linux (192.168.20.2) — Simulation d'attaques (Ping Flood, Hydra SSH)
       ▼
[ TIER 2 : Passerelle de Sécurité Inline ]
       │  Ubuntu Server — Routage IP Forwarding + Suricata (AF_PACKET) + Module IA Python
       │  ens37 (192.168.20.1) <---> ens33 (192.168.10.1)
       ▼
[ TIER 3 : Zone Interne (VMnet3 - 192.168.10.0/24) ]
       ├── Windows Server 2022 (192.168.10.10) — Contrôleur de Domaine (estg.local), DNS, DHCP, GPO
       └── Windows 11 (192.168.10.20) — Poste client étudiant verrouillé (Passerelle : 192.168.10.1)
```

*(Voir le schéma détaillé dans [`docs/architecture.png`](docs/architecture.png) et le rapport complet dans [`docs/rapport-SFE.pdf`](docs/rapport-SFE.pdf)).*

---

## ⚙️ Pipeline de Traitement IA

Le module d'intelligence artificielle suit un pipeline séquentiel en 4 étapes :

```text
Trafic Réseau ──► Suricata (eve.json) ──► extraction.py ──► dataset.csv
                                                                 │
Résultat (Normal / Attaque) ◄── predict.py ◄── model_rf.pkl ◄── train.py ◄── dataset_clean.csv ◄── nettoyage.py
```

* **`extraction.py`** : Analyse le fichier journal `/var/log/suricata/eve.json`, extrait les caractéristiques réseau (`src_ip`, `dest_ip`, `proto`, `event_type`) et étiquette chaque événement (`attaque` si `event_type == "alert"`, sinon `normal`).
* **`nettoyage.py`** : Nettoie les données brutes en supprimant les valeurs manquantes et les doublons pour générer `dataset_clean.csv`.
* **`train.py`** : Encode les variables catégorielles (`proto`, `event_type`), divise le jeu de données (70 % entraînement / 30 % test), entraîne le classifieur **Random Forest** et sauvegarde le modèle (`model_rf.pkl`) ainsi que les encodeurs (`encoder_*.pkl`).
* **`predict.py`** : Charge le modèle et les encodeurs sauvegardés pour prédire en ligne de commande si un événement réseau est `normal` ou une `attaque`.

---

## 📂 Structure du Dépôt

```text
N-IPS-Suricata-RandomForest/
├── README.md                  # Documentation principale du projet
├── requirements.txt           # Dépendances Python requises
├── .gitignore                 # Fichiers ignorés par Git
├── docs/
│   ├── rapport-SFE.pdf        # Rapport complet du Stage de Fin d'Études
│   └── architecture.png       # Schéma de la topologie réseau en 3 tiers
├── suricata/
│   └── local.rules            # Règles de détection personnalisées (ICMP, Scan SSH, Brute Force SSH)
└── src/
    ├── extraction.py          # Extraction des logs Suricata (eve.json -> CSV)
    ├── nettoyage.py           # Nettoyage et déduplication du dataset
    ├── train.py               # Entraînement et sauvegarde du modèle Random Forest
    └── predict.py             # Classification d'événements réseau à partir du modèle entraîné
```

---

## 🚀 Installation et Utilisation

### 1. Prérequis et installation des dépendances Python

Assurez-vous d'avoir **Python 3** installé, puis installez les bibliothèques nécessaires :

```bash
git clone [https://github.com/TON-PSEUDO-GITHUB/N-IPS-Suricata-RandomForest.git](https://github.com/TON-PSEUDO-GITHUB/N-IPS-Suricata-RandomForest.git)
cd N-IPS-Suricata-RandomForest
pip install -r requirements.txt
```

### 2. Configuration des règles Suricata

Copiez les règles personnalisées dans le répertoire de configuration de Suricata et rechargez le service :

```bash
sudo cp suricata/local.rules /etc/suricata/rules/local.rules
sudo suricata -T -c /etc/suricata/suricata.yaml
sudo systemctl restart suricata
```

### 3. Exécution du pipeline Machine Learning

Depuis le dossier `src/` :

```bash
cd src

# 1. Extraire les événements depuis /var/log/suricata/eve.json
python3 extraction.py

# 2. Nettoyer le dataset généré
python3 nettoyage.py

# 3. Entraîner le modèle Random Forest et sauvegarder les fichiers .pkl
python3 train.py

# 4. Tester une prédiction sur un événement réseau
python3 predict.py
```

---

## 📊 Résultats et Perspectives

* **Détection périmétrique :** Suricata en mode *Inline* (`AF_PACKET`) a permis d'intercepter et de journaliser avec succès les attaques simulées depuis Kali Linux (*Ping Flood* ICMP et attaque par force brute SSH via *Hydra*).
* **Performance du modèle IA :** Le prototype Random Forest atteint une précision (*accuracy*) d'environ **66,7 %** sur le jeu de test expérimental.
* **Améliorations futures :**
  * Enrichir le dataset avec un volume de trafic plus large et davantage de scénarios d'attaques (scans de ports avancés, attaques Web, DDoS).
  * Intégrer de nouvelles caractéristiques (*features*) telles que les ports source/destination, la fréquence des requêtes et le volume d'octets échangés.
  * Automatiser la lecture continue de `eve.json` pour une classification et un blocage automatisés en temps réel.

---

## 🛠️ Technologies Utilisées

* **Systèmes & Réseaux :** Windows Server 2022 (AD DS, DNS, DHCP, GPO), Windows 11, Ubuntu Server, Kali Linux
* **Sécurité & Simulation :** Suricata (N-IPS Inline / `AF_PACKET`), Hydra, VMware Workstation
* **Data & Intelligence Artificielle :** Python 3, Pandas, Scikit-learn, Joblib
