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