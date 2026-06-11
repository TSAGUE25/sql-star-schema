# Modélisation en Étoile — Data Warehouse Analytique

> **Construire un entrepôt de données pour piloter la performance commerciale**

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Domaine](https://img.shields.io/badge/Domaine-Data%20Engineering-green)
![Statut](https://img.shields.io/badge/Statut-Portfolio-orange)
![Données](https://img.shields.io/badge/Données-Simulées%2FAnonymisées-lightgrey)

---

## Contexte métier

Un entrepôt de données (Data Warehouse) organisé en schéma étoile est la fondation du reporting analytique scalable. Il sépare les données transactionnelles (OLTP) des données analytiques (OLAP).

---

## Problème traité

Concevoir et implémenter un schéma en étoile complet avec table de faits et dimensions (temps, client, produit, région, commercial), charger les données via un ETL Python et produire des requêtes ROLLUP/CUBE analytiques.

---

## Solution proposée

Star schema SQLite : fait_ventes + 5 dimensions. ETL Python avec résolution des clés de substitution (surrogate keys). Requêtes ROLLUP, Pareto, cohort analysis sur la BDD analytique.

---

## Technologies utilisées

| Outil | Usage |
|-------|-------|
| Python 3.10+ | Langage principal |
| pandas / numpy | Manipulation des données |
| scikit-learn | Machine Learning & preprocessing |
| matplotlib / seaborn | Visualisation |
| Jupyter Notebook | Exploration interactive |

> Voir `requirements.txt` pour la liste complète.

---

## Structure du projet

```
sql-star-schema/
├── README.md              ← Ce fichier
├── PORTFOLIO.md           ← Documentation complète du cas d'usage
├── .gitignore
├── requirements.txt
├── notebooks/             ← Jupyter Notebooks d'exploration
├── src/                   ← Code Python modulaire
├── data_sample/           ← Données simulées (anonymisées)
├── figures/               ← Graphiques et visualisations
├── reports/               ← Rapports et synthèses
└── docs/                  ← Documentation complémentaire
```

---

## Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/TSAGUE25/sql-star-schema.git
cd sql-star-schema

# 2. Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate    # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer Jupyter
jupyter notebook
```

---

## Métriques clés (données simulées)

```
Temps de requête analytique, complétude des dimensions, Pareto 80/20
```

---

## Valeur métier

Fondation pour un Data Warehouse productif. Self-service BI via Power BI.

---

## Limites

SQLite en démo (pas de partitionnement). Pas de SCD Type 2 implémenté.

---

## Prochaines améliorations

Migration vers PostgreSQL/Snowflake. Ajout SCD Type 2. Connexion Power BI.

---

## Avertissement — Confidentialité

> **Toutes les données utilisées dans ce projet sont simulées, synthétiques ou anonymisées.**
> Aucune donnée réelle, confidentielle ou propriétaire n'est présente dans ce dépôt.
> Ce projet est un cas d'usage pédagogique à destination du portfolio professionnel d'Emmanuel TSAGUE.

---

## Contributors

**TSAGUE EMMANUEL** - Data Scientist  
Specialise en Machine Learning, Data Analysis et systemes decisionnels.  
Formation Datascientest 2024 | EDF MAD EDVANCE  
Email : [emmatsague@yahoo.fr](mailto:emmatsague@yahoo.fr)  
LinkedIn : [emmanuel-tsague-114295414](https://www.linkedin.com/in/emmanuel-tsague-114295414)  
GitHub : [github.com/TSAGUE25](https://github.com/TSAGUE25)

