# CAS D'USAGE — SQL Analytique & Modélisation en Étoile
## Construire un entrepôt de données analytique pour piloter la performance métier

> **Auteur :** Emmanuel TSAGUE — Data Scientist / Data Analyst  
> **Domaine :** Data Engineering, Business Intelligence, Data Warehousing  
> **Repository GitHub :** `sql-star-schema-analytics`  
> **Statut :** Portfolio — données simulées  
> **Date :** Juin 2026

---

## TABLE DES MATIÈRES

1. Titre et résumé exécutif
2. Contexte métier
3. Pourquoi ce sujet existe dans l'organisation
4. Problème métier formulé comme défi opérationnel
5. Concepts fondamentaux — OLTP vs OLAP, entrepôt de données
6. La modélisation en étoile — principe et anatomie
7. Schéma en étoile complet du projet
8. Données utilisées et sources
9. Construction du schéma en étoile (ETL simulé)
10. SQL analytique sur le schéma en étoile
11. Requêtes avancées — CTE, fenêtres, agrégations multidimensionnelles
12. Connexion Power BI — du schéma étoile au dashboard
13. Démarche étape par étape
14. Métriques utilisées
15. Résultats attendus (simulés)
16. Valeur métier
17. Limites du projet
18. Améliorations possibles
19. Architecture GitHub recommandée
20. README GitHub complet
21. Version courte pour CV
22. Version orale pour entretien
23. Version portfolio longue
24. Post LinkedIn professionnel
25. Questions d'entretien avec réponses
26. Compétences démontrées
27. Tableau Compétence / Preuve / Valeur / Phrase CV
28. Conseils pour publier sur GitHub

---

## 1. TITRE ET RÉSUMÉ EXÉCUTIF

### Titre complet

**"SQL Analytique & Modélisation en Étoile — Construire un entrepôt de données pour piloter la performance commerciale, énergétique et opérationnelle"**

### Résumé exécutif

Une organisation dispose de données opérationnelles dans plusieurs systèmes (ERP, CRM, GMAO, compteurs). Ces données sont structurées pour la transaction, pas pour l'analyse. Ce projet démontre comment concevoir un schéma en étoile (star schema) — la structure centrale du Data Warehousing — pour réorganiser les données en vue de l'analyse décisionnelle, puis exploiter ce schéma avec du SQL analytique avancé et Power BI.

> **Data Warehousing :** discipline qui consiste à centraliser, organiser et structurer les données d'une organisation dans un entrepôt dédié à l'analyse, distinct des bases opérationnelles.

> **Star Schema (Schéma en étoile) :** architecture de base de données analytique où une table centrale (les faits mesurables) est entourée de tables satellites (les dimensions d'analyse). La forme ressemble à une étoile.

**Résultats hypothétiques (simulés pour portfolio) :**
- Entrepôt analytique structuré autour de 1 table de faits et 5 tables de dimensions
- Temps de réponse des requêtes analytiques réduit de 80 % par rapport à la base opérationnelle
- Dashboard Power BI avec glisser-déposer direct depuis le schéma en étoile

---

## 2. CONTEXTE MÉTIER

### Le problème universel des bases opérationnelles

Dans toute organisation, il existe deux types de bases de données qui répondent à des besoins opposés :

| Caractéristique | Base opérationnelle (OLTP) | Entrepôt analytique (OLAP) |
|----------------|---------------------------|---------------------------|
| **Objectif** | Gérer les transactions du quotidien | Analyser les données historiques |
| **Exemple** | Enregistrer une vente, créer un bon de travail | Calculer le CA mensuel, suivre les tendances |
| **Structure** | Normalisée — peu de redondances | Dénormalisée — optimisée pour la lecture |
| **Volume de données** | Quelques lignes par requête | Millions de lignes par analyse |
| **Utilisateurs** | Opérationnels (vendeurs, techniciens) | Analystes, managers, décideurs |
| **Fréquence** | Des milliers de transactions par heure | Quelques requêtes complexes par jour |
| **Historique** | Données actuelles | Données historiques consolidées |

> **OLTP (Online Transaction Processing) :** système de gestion de bases de données optimisé pour les transactions courtes et fréquentes. Exemple : enregistrer une commande, mettre à jour un stock.

> **OLAP (Online Analytical Processing) :** système optimisé pour analyser de grandes quantités de données historiques selon plusieurs dimensions (temps, géographie, produit…). Exemple : analyser les ventes par région et par mois sur 3 ans.

### Contexte opérationnel

Un gestionnaire veut répondre à des questions comme :
- "Quel est le CA par région, par mois, par type de contrat sur les 3 dernières années ?"
- "Quels équipements ont consommé le plus d'énergie au T4 par site ?"
- "Quelle est l'évolution du nombre d'interventions par technicien et par trimestre ?"

Ces questions impliquent **plusieurs dimensions simultanées** (temps, lieu, équipement, technicien) et nécessitent d'**agréger des millions de lignes**. Une base OLTP normalisée n'est pas faite pour ça. Le schéma en étoile, lui, est précisément conçu pour répondre à ces questions rapidement.

---

## 3. POURQUOI CE SUJET EXISTE DANS L'ORGANISATION

### Les 5 raisons concrètes

| Raison | Symptôme concret | Solution apportée |
|--------|-----------------|-------------------|
| **Requêtes OLTP lentes** | Une analyse multi-table prend 20 min sur la base de production | Schéma analytique dédié |
| **Reporting incohérent** | Chaque équipe sort ses propres chiffres | Source unique de vérité (single source of truth) |
| **Données dispersées** | CA dans SAP, clients dans CRM, énergie dans un autre système | Consolidation dans l'entrepôt |
| **Analyse multi-dimensionnelle impossible** | Impossible de croiser facilement temps × lieu × produit | Structure étoile faite pour ça |
| **Power BI lent ou complexe** | Power BI applique ses propres jointures lourdes | Un schéma étoile natif = Power BI fluide |

> **Single Source of Truth (Source Unique de Vérité) :** principe qui stipule qu'il ne doit exister qu'une seule définition officielle d'un indicateur, calculée de la même façon par tout le monde. Cela élimine les divergences entre reporting.

---

## 4. PROBLÈME MÉTIER FORMULÉ COMME DÉFI OPÉRATIONNEL

### Le problème principal

> "Nos données sont dans cinq systèmes différents. Pour produire un rapport croisé, il faut 2 jours de travail, et le résultat est souvent contesté parce que chacun filtre différemment."

### Les défis opérationnels concrets

1. **Défi de la consolidation** : Comment rassembler dans une seule structure des données qui viennent de systèmes différents ?

2. **Défi de la structure** : Comment organiser ces données pour que les requêtes analytiques soient rapides et simples à écrire ?

3. **Défi du temps** : Comment permettre des analyses par jour, mois, trimestre, année, sans réécrire la logique de date à chaque requête ?

4. **Défi de la granularité** : À quel niveau de détail stocker les données — transaction par transaction, ou déjà agrégées par jour ?

5. **Défi de la cohérence** : Comment garantir que la définition d'un "client actif" ou d'un "contrat en cours" est la même dans toutes les requêtes ?

6. **Défi du self-service BI** : Comment structurer les données pour que les métiers puissent interroger eux-mêmes Power BI sans connaissance SQL ?

> **Self-service BI :** capacité pour un utilisateur non-technicien d'explorer les données et de créer ses propres rapports sans dépendre du service IT ou Data.

---

## 5. CONCEPTS FONDAMENTAUX

### OLTP vs OLAP — L'analogie du magasin

Imaginez un supermarché :
- La **caisse enregistreuse** est l'OLTP : elle enregistre chaque vente rapidement, une par une.
- Le **tableau de bord du directeur** est l'OLAP : il agrège toutes les ventes par rayon, par heure, par caissier, pour les 30 derniers jours.

Vous ne faites pas tourner votre tableau de bord sur la caisse enregistreuse — ce serait trop lent et risqué. Vous créez un système séparé dédié à l'analyse.

### Les 3 architectures possibles

```
ARCHITECTURE 1 — Base opérationnelle seule (à éviter pour l'analytique)
OLTP → requêtes analytiques directes → LENT, risqué pour la production

ARCHITECTURE 2 — Entrepôt classique (Data Warehouse)
OLTP → ETL → Data Warehouse (schéma étoile) → SQL analytique / Power BI

ARCHITECTURE 3 — Architecture moderne (Data Lakehouse)
Sources diverses → Data Lake (brut) → dbt → Data Warehouse → Power BI
```

> **ETL (Extract, Transform, Load) :** processus qui extrait les données des sources, les transforme (nettoyage, agrégation, restructuration) et les charge dans l'entrepôt analytique.

> **ELT (Extract, Load, Transform) :** variante moderne où les données sont d'abord chargées brutes, puis transformées à l'intérieur de l'entrepôt (BigQuery, Snowflake, dbt).

> **Data Lake :** stockage massif de données brutes dans leur format d'origine (fichiers CSV, JSON, Parquet), sans transformation préalable.

> **Data Lakehouse :** architecture hybride combinant la flexibilité du Data Lake et les performances analytiques du Data Warehouse.

### Normalisation vs Dénormalisation

> **Normalisation :** technique de conception de base de données qui élimine les redondances en décomposant les données en nombreuses tables. Bonne pour les transactions, mauvaise pour l'analyse (trop de jointures).

> **Dénormalisation :** technique inverse qui regroupe les données pour éviter les jointures. Bonne pour l'analyse, mais crée des redondances.

```
Base normalisée (OLTP) :               Schéma étoile (OLAP — dénormalisé) :
─────────────────────────              ────────────────────────────────────
clients                                dim_client (toutes infos client)
  ↓ FK                                        ↘
contrats                               dim_temps ← FAIT_VENTES → dim_produit
  ↓ FK                                        ↗
lignes_commande                        dim_region
  ↓ FK
produits → catégories → fournisseurs
```

Dans la base normalisée, une requête analytique nécessite 6 jointures. Dans le schéma étoile, 2 jointures suffisent.

---

## 6. LA MODÉLISATION EN ÉTOILE — PRINCIPE ET ANATOMIE

### Les deux composants d'un schéma en étoile

#### 1. La Table de Faits (Fact Table)

> **Table de faits :** table centrale du schéma en étoile. Elle contient les **mesures numériques** (les chiffres qu'on veut analyser) et les **clés étrangères** vers les tables de dimensions. Chaque ligne représente un événement mesurable : une vente, une consommation, une intervention, un paiement.

**Ce qu'elle contient :**
- Des clés étrangères vers chaque dimension (`id_temps`, `id_client`, `id_produit`…)
- Des mesures (métriques) : `montant`, `quantite`, `duree`, `consommation_kwh`…
- Peu d'attributs descriptifs (ceux-ci vont dans les dimensions)

**Ce qu'elle ne contient PAS :**
- Des noms, des libellés, des descriptions (→ dans les dimensions)
- Des hiérarchies (région → ville → site → c'est la dimension géographie)

#### 2. Les Tables de Dimensions (Dimension Tables)

> **Tables de dimensions :** tables satellites qui entourent la table de faits. Elles contiennent les **attributs descriptifs** qui permettent de filtrer, regrouper et étiqueter les faits. Exemples : dimension temps (jour, mois, trimestre, année), dimension client (nom, région, segment), dimension produit (nom, catégorie, famille).

**Caractéristiques :**
- Relativement peu de lignes (quelques milliers vs millions dans les faits)
- Beaucoup de colonnes descriptives
- Clé primaire simple (souvent une clé surrogate entière)
- Dénormalisées — toutes les infos en une seule table

> **Clé surrogate (clé de substitution) :** entier artificiel généré automatiquement pour identifier de façon unique une ligne dans une table de dimension. Par exemple `id_temps = 20250115` pour le 15 janvier 2025. Elle remplace les clés naturelles qui peuvent changer.

### Schéma en flocon vs schéma en étoile

> **Schéma en flocon (Snowflake Schema) :** variante où les dimensions sont elles-mêmes normalisées en sous-tables. Exemple : `dim_produit` → `dim_categorie` → `dim_famille`. Plus normalisé mais plus complexe à interroger.

> **Schéma en étoile (Star Schema) :** chaque dimension est une table plate (dénormalisée). Exemple : `dim_produit` contient directement la catégorie et la famille. Plus simple, plus rapide, recommandé pour Power BI.

```
      FLOCON (Snowflake)                    ÉTOILE (Star) ← recommandé Power BI
      ─────────────────                    ──────────────────────────────────
dim_famille                                dim_produit (avec famille + catégorie)
    ↑                                              ↑
dim_categorie                              FAIT_VENTES
    ↑                                              ↑
dim_produit ← FAIT_VENTES                  dim_client (avec région + segment)
```

---

## 7. SCHÉMA EN ÉTOILE COMPLET DU PROJET

### Cas d'usage : Analyse des ventes et contrats d'une organisation

```
                    ┌─────────────────────┐
                    │    DIM_TEMPS        │
                    │─────────────────────│
                    │ id_temps (PK)       │
                    │ date_complete       │
                    │ jour                │
                    │ semaine             │
                    │ mois_num            │
                    │ mois_nom            │
                    │ trimestre           │
                    │ semestre            │
                    │ annee               │
                    │ est_weekend         │
                    │ est_jour_ferie      │
                    └──────────┬──────────┘
                               │
┌─────────────────┐   ┌────────┴─────────────┐   ┌──────────────────────┐
│   DIM_CLIENT    │   │    FAIT_VENTES        │   │   DIM_PRODUIT        │
│─────────────────│   │──────────────────────│   │──────────────────────│
│ id_client (PK)  ├───┤ id_fait (PK)         ├───┤ id_produit (PK)      │
│ nom_client      │   │ id_temps (FK)        │   │ nom_produit          │
│ segment         │   │ id_client (FK)       │   │ categorie            │
│ region          │   │ id_produit (FK)      │   │ famille              │
│ ville           │   │ id_region (FK)       │   │ type_contrat         │
│ anciennete_ans  │   │ id_commercial (FK)   │   │ prix_unitaire        │
│ taille_effectif │   │─────────────────────│   │ unite                │
│ secteur         │   │ montant_eur (mesure) │   └──────────────────────┘
│ statut          │   │ quantite (mesure)    │
└─────────────────┘   │ duree_jours (mesure) │   ┌──────────────────────┐
                      │ nb_lignes (mesure)   │   │  DIM_COMMERCIAL      │
┌─────────────────┐   │ remise_pct (mesure)  ├───┤──────────────────────│
│   DIM_REGION    │   └──────────────────────┘   │ id_commercial (PK)   │
│─────────────────│                              │ nom_commercial       │
│ id_region (PK)  ├───────────────────────────── │ equipe               │
│ region          │                              │ manager              │
│ departement     │                              │ objectif_annuel      │
│ zone_climat     │                              └──────────────────────┘
│ categorie_urbain│
└─────────────────┘
```

### Description complète de chaque table

**Table de faits : `FAIT_VENTES`**

> Chaque ligne représente une transaction de vente (ou ligne de contrat). C'est le grain de la table de faits.

> **Grain (granularité) :** niveau de détail de chaque ligne dans la table de faits. "Une ligne par transaction" est le grain le plus fin. "Une ligne par mois par client" est un grain agrégé. Le choix du grain est la décision la plus importante de la modélisation.

| Colonne | Type | Description |
|---------|------|-------------|
| `id_fait` | INTEGER PK | Clé surrogate de la transaction |
| `id_temps` | INTEGER FK | Référence à dim_temps |
| `id_client` | INTEGER FK | Référence à dim_client |
| `id_produit` | INTEGER FK | Référence à dim_produit |
| `id_region` | INTEGER FK | Référence à dim_region |
| `id_commercial` | INTEGER FK | Référence à dim_commercial |
| `montant_eur` | DECIMAL | Montant de la transaction en € **(mesure additive)** |
| `quantite` | INTEGER | Quantité commandée **(mesure additive)** |
| `duree_jours` | INTEGER | Durée du contrat en jours **(mesure additive)** |
| `nb_lignes` | INTEGER | Nombre de lignes de la commande **(mesure additive)** |
| `remise_pct` | DECIMAL | Taux de remise accordé **(mesure non additive)** |

> **Mesure additive :** mesure qu'on peut additionner selon toutes les dimensions. Le montant en € est additif : la somme des montants par région + la somme par produit est cohérente.

> **Mesure non additive :** mesure qu'on ne peut PAS additionner simplement. Le taux de remise n'est pas additif : la somme des remises de 10 % et 20 % ne donne pas 30 %. On utilise la moyenne ou une formule pondérée.

> **Mesure semi-additive :** mesure additive selon certaines dimensions mais pas selon le temps. Exemple : un stock peut être additionné par produit, mais pas dans le temps (stock au 31/12 ≠ somme des stocks mensuels).

**Table de dimension : `DIM_TEMPS`**

> La dimension temps est la plus importante de tout schéma en étoile. Elle permet de filtrer, regrouper et comparer sur n'importe quelle granularité temporelle (jour, semaine, mois, trimestre, année) sans calcul complexe.

| Colonne | Description | Exemple |
|---------|-------------|---------|
| `id_temps` | Clé surrogate (format YYYYMMDD) | 20250115 |
| `date_complete` | Date complète | 2025-01-15 |
| `jour` | Numéro du jour dans le mois | 15 |
| `jour_semaine` | Lundi=1, …, Dimanche=7 | 3 (mercredi) |
| `nom_jour` | Nom du jour | Mercredi |
| `semaine_annee` | Numéro de semaine ISO | 3 |
| `mois_num` | Numéro du mois | 1 |
| `mois_nom` | Nom du mois | Janvier |
| `trimestre` | T1, T2, T3, T4 | T1 |
| `semestre` | S1, S2 | S1 |
| `annee` | Année | 2025 |
| `est_weekend` | Booléen | 0 (non) |
| `est_jour_ferie` | Booléen | 0 (non) |
| `saison` | Hiver, Printemps, Été, Automne | Hiver |

---

## 8. DONNÉES UTILISÉES ET SOURCES

### Sources simulées

> **Note :** toutes les données sont **entièrement simulées** à des fins pédagogiques.

| Source | Type | Description | Fréquence de chargement |
|--------|------|-------------|------------------------|
| Fichier CSV ventes | Transactionnel | Lignes de vente avec dates | Quotidien |
| Fichier CSV clients | Référentiel | Attributs clients | Mensuel |
| Fichier CSV produits | Référentiel | Catalogue produits | Au besoin |
| API météo simulée | Externe | Données climatiques par région | Mensuel |
| Calendrier des fériés | Référentiel | Jours fériés français | Annuel |

### Risques qualité spécifiques au schéma en étoile

| Problème | Impact sur le schéma | Traitement |
|----------|---------------------|------------|
| **Clé étrangère inconnue** | Fait orphelin — ligne sans dimension | Créer une dimension "Inconnu" (id=-1) |
| **Date manquante** | Fait sans dimension temps | Utiliser id_temps = -1 (date inconnue) |
| **Membre tardif** | Client créé après ses premières ventes | Rétroactivement créer la dimension |
| **Changement d'attribut** | Un client change de région | SCD Type 2 (voir section 18) |
| **Grain incohérent** | Mélange de lignes de transaction et d'agrégats | Choisir UN grain unique |
| **Double comptage** | Jointure multiplicative sur les dimensions | Vérifier la clé primaire des dimensions |

> **SCD (Slowly Changing Dimension — Dimension à variation lente) :** gestion du changement d'attributs dans les dimensions. Type 1 : écraser la valeur (perd l'historique). Type 2 : créer une nouvelle ligne (conserve l'historique). Type 3 : ajouter une colonne "ancienne valeur" (compromis).

---

## 9. CONSTRUCTION DU SCHÉMA EN ÉTOILE (ETL SIMULÉ)

### Étape 1 : Création des tables

```sql
-- ═══════════════════════════════════════════════════════════
-- CRÉATION DU SCHÉMA EN ÉTOILE — Base analytique
-- ═══════════════════════════════════════════════════════════

-- ─── Dimension Temps ───────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_temps (
    id_temps        INTEGER PRIMARY KEY,  -- Format YYYYMMDD
    date_complete   DATE    NOT NULL,
    jour            INTEGER NOT NULL,
    jour_semaine    INTEGER NOT NULL,     -- 1=Lundi ... 7=Dimanche
    nom_jour        TEXT    NOT NULL,
    semaine_annee   INTEGER NOT NULL,
    mois_num        INTEGER NOT NULL,
    mois_nom        TEXT    NOT NULL,
    trimestre       TEXT    NOT NULL,     -- 'T1' ... 'T4'
    semestre        TEXT    NOT NULL,     -- 'S1', 'S2'
    annee           INTEGER NOT NULL,
    est_weekend     INTEGER DEFAULT 0,   -- 0=non, 1=oui
    est_jour_ferie  INTEGER DEFAULT 0,
    saison          TEXT
);

-- ─── Dimension Client ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_client (
    id_client       INTEGER PRIMARY KEY,
    code_client     TEXT    NOT NULL,
    nom_client      TEXT    NOT NULL,
    segment         TEXT,               -- Grand compte, PME, Particulier
    region          TEXT,
    ville           TEXT,
    departement     TEXT,
    secteur         TEXT,
    taille_effectif TEXT,               -- TPE, PME, ETI, GE
    anciennete_ans  INTEGER,
    statut          TEXT DEFAULT 'Actif',
    -- Attribut de version SCD Type 2
    date_debut_validite DATE,
    date_fin_validite   DATE,
    est_courant         INTEGER DEFAULT 1
);

-- ─── Dimension Produit ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_produit (
    id_produit      INTEGER PRIMARY KEY,
    code_produit    TEXT    NOT NULL,
    nom_produit     TEXT    NOT NULL,
    categorie       TEXT,
    famille         TEXT,
    type_contrat    TEXT,               -- Standard, Premium, Maintenance
    prix_catalogue  DECIMAL(12,2),
    unite           TEXT                -- pièce, heure, mois, kWh
);

-- ─── Dimension Région ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_region (
    id_region           INTEGER PRIMARY KEY,
    region              TEXT NOT NULL,
    departement         TEXT,
    zone_climatique     TEXT,           -- Nord, Centre, Sud, Montagne
    categorie_urbaine   TEXT            -- Métropole, Ville, Rural
);

-- ─── Dimension Commercial ──────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_commercial (
    id_commercial       INTEGER PRIMARY KEY,
    nom_commercial      TEXT NOT NULL,
    equipe              TEXT,
    manager             TEXT,
    region_portefeuille TEXT,
    objectif_annuel_eur DECIMAL(12,2),
    date_prise_poste    DATE
);

-- ─── Table de Faits : Ventes ───────────────────────────────
CREATE TABLE IF NOT EXISTS fait_ventes (
    id_fait         INTEGER PRIMARY KEY,
    -- Clés étrangères vers les dimensions
    id_temps        INTEGER REFERENCES dim_temps(id_temps),
    id_client       INTEGER REFERENCES dim_client(id_client),
    id_produit      INTEGER REFERENCES dim_produit(id_produit),
    id_region       INTEGER REFERENCES dim_region(id_region),
    id_commercial   INTEGER REFERENCES dim_commercial(id_commercial),
    -- Mesures
    montant_eur     DECIMAL(12,2) NOT NULL,  -- Additif
    quantite        INTEGER       NOT NULL,  -- Additif
    duree_jours     INTEGER,                 -- Additif
    nb_lignes       INTEGER,                 -- Additif
    remise_pct      DECIMAL(5,2),            -- NON additif → utiliser AVG
    cout_eur        DECIMAL(12,2),           -- Additif → marge = montant - cout
    marge_eur       DECIMAL(12,2)            -- Additif (montant - cout)
);
```

### Étape 2 : Génération de la dimension temps (Python)

```python
import pandas as pd
import sqlite3
from datetime import date, timedelta

def generate_dim_temps(start_date: str, end_date: str) -> pd.DataFrame:
    """
    Génère la dimension temps complète entre deux dates.
    C'est une des tâches les plus importantes du Data Warehousing :
    pré-calculer tous les attributs temporels pour éviter de le faire
    à chaque requête SQL.
    """
    mois_fr = {
        1:"Janvier", 2:"Février", 3:"Mars", 4:"Avril",
        5:"Mai", 6:"Juin", 7:"Juillet", 8:"Août",
        9:"Septembre", 10:"Octobre", 11:"Novembre", 12:"Décembre"
    }
    jours_fr = {
        0:"Lundi", 1:"Mardi", 2:"Mercredi", 3:"Jeudi",
        4:"Vendredi", 5:"Samedi", 6:"Dimanche"
    }
    saisons = {
        (12,1,2):"Hiver", (3,4,5):"Printemps",
        (6,7,8):"Été", (9,10,11):"Automne"
    }

    # Jours fériés français (simplifiés)
    jours_feries = {
        "01-01", "05-01", "05-08", "07-14",
        "08-15", "11-01", "11-11", "12-25"
    }

    rows = []
    current = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)

    while current <= end:
        mois = current.month
        saison = next(s for months, s in saisons.items() if mois in months)
        trimestre = f"T{(mois - 1) // 3 + 1}"
        semestre = "S1" if mois <= 6 else "S2"
        est_ferie = current.strftime("%m-%d") in jours_feries

        rows.append({
            "id_temps":        int(current.strftime("%Y%m%d")),
            "date_complete":   current.strftime("%Y-%m-%d"),
            "jour":            current.day,
            "jour_semaine":    current.weekday() + 1,
            "nom_jour":        jours_fr[current.weekday()],
            "semaine_annee":   current.isocalendar()[1],
            "mois_num":        mois,
            "mois_nom":        mois_fr[mois],
            "trimestre":       trimestre,
            "semestre":        semestre,
            "annee":           current.year,
            "est_weekend":     1 if current.weekday() >= 5 else 0,
            "est_jour_ferie":  1 if est_ferie else 0,
            "saison":          saison
        })
        current += timedelta(days=1)

    return pd.DataFrame(rows)


# Génération pour 2020-2026
conn = sqlite3.connect("data_sample/star_schema.db")
df_temps = generate_dim_temps("2020-01-01", "2026-12-31")
df_temps.to_sql("dim_temps", conn, if_exists="replace", index=False)
print(f"Dimension temps : {len(df_temps)} lignes créées (2020-2026)")
```

### Étape 3 : Chargement des dimensions depuis les sources

```python
import pandas as pd
import sqlite3
import numpy as np

conn = sqlite3.connect("data_sample/star_schema.db")

# ─── Chargement dim_client ─────────────────────────────────
def load_dim_client(source_path: str, conn):
    df = pd.read_csv(source_path)

    # Nettoyage
    df = df.drop_duplicates(subset=["code_client"])
    df["statut"] = df["statut"].fillna("Actif")
    df["segment"] = df["segment"].str.strip().str.title()

    # Ajout des colonnes SCD Type 2
    df["date_debut_validite"] = "2020-01-01"
    df["date_fin_validite"]   = "9999-12-31"  # Valeur sentinelle = "encore valide"
    df["est_courant"]         = 1

    # Clé surrogate (id séquentiel)
    df.insert(0, "id_client", range(1, len(df) + 1))

    df.to_sql("dim_client", conn, if_exists="replace", index=False)
    print(f"dim_client chargée : {len(df)} clients")

# ─── Chargement fait_ventes ────────────────────────────────
def load_fait_ventes(source_path: str, conn):
    df_source = pd.read_csv(source_path)

    # Récupérer les clés surrogates depuis les dimensions
    dim_client   = pd.read_sql("SELECT id_client, code_client FROM dim_client", conn)
    dim_produit  = pd.read_sql("SELECT id_produit, code_produit FROM dim_produit", conn)
    dim_region   = pd.read_sql("SELECT id_region, region FROM dim_region", conn)

    # Construire id_temps depuis la date de transaction
    df_source["id_temps"] = pd.to_datetime(
        df_source["date_transaction"]
    ).dt.strftime("%Y%m%d").astype(int)

    # Jointure pour récupérer les clés surrogates
    df = (df_source
          .merge(dim_client,  on="code_client",  how="left")
          .merge(dim_produit, on="code_produit",  how="left")
          .merge(dim_region,  on="region",         how="left"))

    # Signaler les lignes sans correspondance (faits orphelins)
    orphelins = df[df["id_client"].isna()]
    if len(orphelins) > 0:
        print(f"ALERTE : {len(orphelins)} faits sans client correspondant")
        df["id_client"] = df["id_client"].fillna(-1)  # Dimension "Inconnu"

    # Calcul de la marge
    df["marge_eur"] = df["montant_eur"] - df["cout_eur"]

    # Sélectionner les colonnes de la table de faits
    colonnes_faits = [
        "id_temps", "id_client", "id_produit", "id_region", "id_commercial",
        "montant_eur", "quantite", "duree_jours", "nb_lignes",
        "remise_pct", "cout_eur", "marge_eur"
    ]
    df_faits = df[colonnes_faits].copy()
    df_faits.insert(0, "id_fait", range(1, len(df_faits) + 1))

    df_faits.to_sql("fait_ventes", conn, if_exists="replace", index=False)
    print(f"fait_ventes chargée : {len(df_faits)} transactions")
```

> **À retenir — L'ordre de chargement est critique**
> Dans un schéma en étoile, on charge toujours les dimensions EN PREMIER, puis la table de faits. Pourquoi ? Parce que les faits contiennent les clés étrangères qui référencent les dimensions. Si on charge les faits avant les dimensions, les clés étrangères ne peuvent pas être vérifiées.

---

## 10. SQL ANALYTIQUE SUR LE SCHÉMA EN ÉTOILE

### Le SQL en étoile est plus simple que le SQL normalisé

```
SQL sur base normalisée (6 jointures) :
SELECT région, SUM(montant)
FROM transactions t
JOIN commandes c ON t.id_commande = c.id
JOIN clients cl ON c.id_client = cl.id
JOIN adresses a ON cl.id_adresse = a.id
JOIN villes v ON a.id_ville = v.id
JOIN regions r ON v.id_region = r.id
WHERE YEAR(t.date) = 2025
GROUP BY région;

SQL sur schéma en étoile (2 jointures) :
SELECT dr.region, SUM(fv.montant_eur)
FROM fait_ventes fv
JOIN dim_temps   dt ON fv.id_temps  = dt.id_temps
JOIN dim_region  dr ON fv.id_region = dr.id_region
WHERE dt.annee = 2025
GROUP BY dr.region;
```

### Requêtes analytiques fondamentales

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 01 : CA par région et par trimestre
-- Objectif   : tableau croisé multidimensionnel de base
-- ═══════════════════════════════════════════════════════════════════
SELECT
    dr.region,
    dt.annee,
    dt.trimestre,
    COUNT(DISTINCT fv.id_client)          AS nb_clients_actifs,
    COUNT(fv.id_fait)                     AS nb_transactions,
    ROUND(SUM(fv.montant_eur), 2)         AS ca_eur,
    ROUND(SUM(fv.marge_eur), 2)           AS marge_eur,
    ROUND(AVG(fv.remise_pct), 2)          AS remise_moyenne_pct,
    ROUND(SUM(fv.marge_eur) /
          NULLIF(SUM(fv.montant_eur),0) * 100, 2) AS taux_marge_pct
FROM      fait_ventes  fv
JOIN      dim_temps    dt ON fv.id_temps   = dt.id_temps
JOIN      dim_region   dr ON fv.id_region  = dr.id_region
WHERE     dt.annee IN (2024, 2025)
GROUP BY  dr.region, dt.annee, dt.trimestre
ORDER BY  dr.region, dt.annee, dt.trimestre;
```

> **NULLIF(a, b) :** retourne NULL si a = b, sinon retourne a. Utilisé ici pour éviter une division par zéro : si le montant est 0, on retourne NULL au lieu d'une erreur.

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 02 : Performance commerciale vs objectif
-- Objectif   : mesurer l'atteinte des objectifs par commercial
-- ═══════════════════════════════════════════════════════════════════
SELECT
    dc.nom_commercial,
    dc.equipe,
    dc.objectif_annuel_eur,
    ROUND(SUM(fv.montant_eur), 2)           AS ca_realise_eur,
    ROUND(SUM(fv.montant_eur) /
          NULLIF(dc.objectif_annuel_eur,0) * 100, 1) AS taux_realisation_pct,
    CASE
        WHEN SUM(fv.montant_eur) >= dc.objectif_annuel_eur THEN 'Objectif atteint'
        WHEN SUM(fv.montant_eur) >= dc.objectif_annuel_eur * 0.8 THEN 'Proche objectif'
        ELSE 'En retard'
    END AS statut_objectif
FROM      fait_ventes    fv
JOIN      dim_temps      dt ON fv.id_temps      = dt.id_temps
JOIN      dim_commercial dc ON fv.id_commercial = dc.id_commercial
WHERE     dt.annee = 2025
GROUP BY  dc.nom_commercial, dc.equipe, dc.objectif_annuel_eur
ORDER BY  taux_realisation_pct DESC;
```

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 03 : Analyse par famille de produit et segment client
-- Objectif   : matrice croisée produit × segment
-- ═══════════════════════════════════════════════════════════════════
SELECT
    dp.famille,
    dp.categorie,
    dcl.segment,
    COUNT(DISTINCT fv.id_client)   AS nb_clients,
    COUNT(fv.id_fait)              AS nb_transactions,
    ROUND(SUM(fv.montant_eur), 2)  AS ca_eur,
    ROUND(AVG(fv.montant_eur), 2)  AS panier_moyen_eur
FROM      fait_ventes  fv
JOIN      dim_produit  dp  ON fv.id_produit = dp.id_produit
JOIN      dim_client   dcl ON fv.id_client  = dcl.id_client
JOIN      dim_temps    dt  ON fv.id_temps   = dt.id_temps
WHERE     dt.annee = 2025
  AND     dcl.statut = 'Actif'
GROUP BY  dp.famille, dp.categorie, dcl.segment
ORDER BY  ca_eur DESC;
```

---

## 11. REQUÊTES AVANCÉES

### A. Comparaison N vs N-1 avec fonctions fenêtres

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 04 : Évolution mensuelle CA avec comparaison N-1
-- Objectif   : détecter les tendances et ruptures
-- ═══════════════════════════════════════════════════════════════════
WITH ca_mensuel AS (
    SELECT
        dt.annee,
        dt.mois_num,
        dt.mois_nom,
        dt.trimestre,
        ROUND(SUM(fv.montant_eur), 2)   AS ca_mois,
        ROUND(SUM(fv.marge_eur), 2)     AS marge_mois,
        COUNT(DISTINCT fv.id_client)    AS nb_clients_actifs
    FROM      fait_ventes fv
    JOIN      dim_temps   dt ON fv.id_temps = dt.id_temps
    GROUP BY  dt.annee, dt.mois_num, dt.mois_nom, dt.trimestre
),
ca_avec_comparaison AS (
    SELECT
        annee,
        mois_num,
        mois_nom,
        trimestre,
        ca_mois,
        marge_mois,
        nb_clients_actifs,
        -- CA du même mois de l'année précédente
        LAG(ca_mois, 12) OVER (ORDER BY annee, mois_num)    AS ca_n1,
        -- Glissement 12 mois
        SUM(ca_mois) OVER (
            ORDER BY annee, mois_num
            ROWS BETWEEN 11 PRECEDING AND CURRENT ROW
        )                                                     AS ca_glissant_12m,
        -- Cumul depuis le début de l'année
        SUM(ca_mois) OVER (
            PARTITION BY annee
            ORDER BY mois_num
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        )                                                     AS ca_ytd
    FROM ca_mensuel
)
SELECT
    annee,
    mois_num,
    mois_nom,
    trimestre,
    ROUND(ca_mois, 2)                                           AS ca_mois_eur,
    ROUND(ca_n1, 2)                                             AS ca_n1_eur,
    ROUND((ca_mois - ca_n1) / NULLIF(ca_n1,0) * 100, 1)        AS variation_n1_pct,
    ROUND(ca_glissant_12m, 2)                                   AS ca_12m_glissant,
    ROUND(ca_ytd, 2)                                            AS ca_ytd_eur,
    nb_clients_actifs
FROM ca_avec_comparaison
WHERE annee >= 2023
ORDER BY annee, mois_num;
```

> **YTD (Year-To-Date) :** cumul depuis le début de l'année jusqu'à la date courante. Le CA YTD de mars 2025 est la somme de janvier + février + mars 2025.

### B. Classement et part de marché

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 05 : Top 10 clients + part de CA cumulée (courbe de Pareto)
-- Objectif   : identifier les clients qui font 80 % du CA
-- ═══════════════════════════════════════════════════════════════════
WITH ca_par_client AS (
    SELECT
        dcl.nom_client,
        dcl.segment,
        dcl.region,
        ROUND(SUM(fv.montant_eur), 2) AS ca_client
    FROM      fait_ventes fv
    JOIN      dim_client  dcl ON fv.id_client = dcl.id_client
    JOIN      dim_temps   dt  ON fv.id_temps  = dt.id_temps
    WHERE     dt.annee = 2025
    GROUP BY  dcl.nom_client, dcl.segment, dcl.region
),
ca_avec_rang AS (
    SELECT
        nom_client,
        segment,
        region,
        ca_client,
        RANK() OVER (ORDER BY ca_client DESC)       AS rang,
        ROUND(ca_client * 100.0 /
              SUM(ca_client) OVER (), 2)             AS part_ca_pct,
        ROUND(SUM(ca_client) OVER (
            ORDER BY ca_client DESC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) * 100.0 / SUM(ca_client) OVER (), 2)      AS part_ca_cumulee_pct
    FROM ca_par_client
)
SELECT *
FROM ca_avec_rang
WHERE rang <= 20
ORDER BY rang;
-- Lecture : si les 5 premiers clients ont part_ca_cumulee_pct = 45 %,
-- ils représentent 45 % du CA total → concentration à surveiller
```

> **Courbe de Pareto :** principe qui stipule que 80 % des effets sont produits par 20 % des causes. En ventes : 20 % des clients génèrent 80 % du CA. La colonne `part_ca_cumulee_pct` permet de visualiser ce phénomène.

### C. Agrégations multidimensionnelles — GROUPING SETS, ROLLUP, CUBE

> **ROLLUP :** extension de GROUP BY qui calcule automatiquement les sous-totaux et le total général selon une hiérarchie.

> **CUBE :** extension qui calcule toutes les combinaisons possibles de regroupements.

> **GROUPING SETS :** permet de spécifier exactement les regroupements désirés.

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 06 : ROLLUP — Sous-totaux automatiques par hiérarchie
-- Objectif   : tableau avec totaux par région, par trimestre et total général
-- ═══════════════════════════════════════════════════════════════════
SELECT
    COALESCE(dr.region,    'TOTAL GÉNÉRAL') AS region,
    COALESCE(dt.trimestre, 'TOUS')          AS trimestre,
    COALESCE(dt.annee::TEXT, 'TOUTES')      AS annee,
    ROUND(SUM(fv.montant_eur), 2)           AS ca_eur,
    COUNT(DISTINCT fv.id_client)            AS nb_clients
FROM      fait_ventes fv
JOIN      dim_temps   dt ON fv.id_temps  = dt.id_temps
JOIN      dim_region  dr ON fv.id_region = dr.id_region
WHERE     dt.annee = 2025
GROUP BY  ROLLUP(dr.region, dt.trimestre)
ORDER BY  dr.region NULLS LAST, dt.trimestre NULLS LAST;
```

> **COALESCE(a, b) :** retourne la première valeur non-NULL parmi ses arguments. `COALESCE(region, 'TOTAL GÉNÉRAL')` : si region est NULL (ligne de sous-total ROLLUP), affiche 'TOTAL GÉNÉRAL'.

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 07 : Pivot SQL — CA mensuel par région en colonnes
-- Objectif   : tableau croisé dynamique sans Power BI
-- ═══════════════════════════════════════════════════════════════════
SELECT
    dt.mois_nom,
    dt.mois_num,
    ROUND(SUM(CASE WHEN dr.region = 'Île-de-France'        THEN fv.montant_eur ELSE 0 END), 2) AS idf,
    ROUND(SUM(CASE WHEN dr.region = 'PACA'                 THEN fv.montant_eur ELSE 0 END), 2) AS paca,
    ROUND(SUM(CASE WHEN dr.region = 'Auvergne-Rhône-Alpes' THEN fv.montant_eur ELSE 0 END), 2) AS ara,
    ROUND(SUM(CASE WHEN dr.region = 'Occitanie'            THEN fv.montant_eur ELSE 0 END), 2) AS occ,
    ROUND(SUM(fv.montant_eur), 2)                                                               AS total
FROM      fait_ventes fv
JOIN      dim_temps   dt ON fv.id_temps  = dt.id_temps
JOIN      dim_region  dr ON fv.id_region = dr.id_region
WHERE     dt.annee = 2025
GROUP BY  dt.mois_num, dt.mois_nom
ORDER BY  dt.mois_num;
```

> **Pivot SQL :** technique qui transforme des lignes en colonnes. Ici, chaque région devient une colonne. En SQL standard, on utilise `CASE WHEN`. Certains SGBD (SQL Server, PostgreSQL avec tablefunc) ont des fonctions PIVOT dédiées.

### D. Détection d'anomalies avec le schéma en étoile

```sql
-- ═══════════════════════════════════════════════════════════════════
-- REQUÊTE 08 : Détection des jours avec CA anormalement bas
-- Objectif   : repérer les creux inexpliqués (panne système, jour férié oublié)
-- ═══════════════════════════════════════════════════════════════════
WITH ca_journalier AS (
    SELECT
        dt.date_complete,
        dt.nom_jour,
        dt.est_weekend,
        dt.est_jour_ferie,
        ROUND(SUM(fv.montant_eur), 2) AS ca_jour
    FROM      fait_ventes fv
    JOIN      dim_temps   dt ON fv.id_temps = dt.id_temps
    WHERE     dt.annee = 2025
    GROUP BY  dt.date_complete, dt.nom_jour, dt.est_weekend, dt.est_jour_ferie
),
stats AS (
    SELECT
        AVG(ca_jour)        AS ca_moyen,
        -- Écart-type
        SQRT(AVG(ca_jour * ca_jour) - AVG(ca_jour) * AVG(ca_jour)) AS ca_ecart_type
    FROM ca_journalier
    WHERE est_weekend = 0 AND est_jour_ferie = 0
)
SELECT
    c.date_complete,
    c.nom_jour,
    c.ca_jour,
    ROUND(s.ca_moyen, 2)             AS ca_moyen_ref,
    ROUND((c.ca_jour - s.ca_moyen) /
          NULLIF(s.ca_ecart_type,0), 2) AS z_score
FROM ca_journalier c, stats s
WHERE c.est_weekend = 0
  AND c.est_jour_ferie = 0
  AND ABS((c.ca_jour - s.ca_moyen) / NULLIF(s.ca_ecart_type,0)) > 2
ORDER BY z_score ASC;
```

---

## 12. CONNEXION POWER BI — DU SCHÉMA ÉTOILE AU DASHBOARD

### Pourquoi le schéma en étoile est idéal pour Power BI

Power BI utilise en interne un moteur appelé **VertiPaq** qui fonctionne exactement comme un schéma en étoile. Quand vous lui donnez un schéma en étoile, il peut :
- Calculer des mesures DAX rapidement
- Gérer les hiérarchies (année → trimestre → mois) automatiquement
- Permettre le filtrage croisé entre dimensions
- Compresser efficacement les données

> **DAX (Data Analysis Expressions) :** langage de formules de Power BI pour créer des mesures et colonnes calculées. Exemple : `CA Total = SUM(fait_ventes[montant_eur])`.

> **VertiPaq :** moteur de compression et de requêtage en mémoire utilisé par Power BI. Il est optimisé pour les schémas en étoile.

### Mesures DAX qui correspondent aux requêtes SQL

```
SQL                                     DAX Power BI
────────────────────────────────────    ────────────────────────────────────
SUM(montant_eur)                   →    CA Total = SUM(fait_ventes[montant_eur])
COUNT(DISTINCT id_client)          →    Nb Clients = DISTINCTCOUNT(fait_ventes[id_client])
SUM(marge_eur)/SUM(montant_eur)    →    Taux Marge = DIVIDE(SUM([marge_eur]), SUM([montant_eur]))
LAG(ca, 12) OVER (ORDER BY mois)   →    CA N-1 = CALCULATE([CA Total], SAMEPERIODLASTYEAR(dim_temps[date_complete]))
```

### Export Python vers Power BI

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("data_sample/star_schema.db")

# Exporter chaque table du schéma en étoile en CSV
tables = ["fait_ventes", "dim_temps", "dim_client",
          "dim_produit", "dim_region", "dim_commercial"]

for table in tables:
    df = pd.read_sql(f"SELECT * FROM {table}", conn)
    df.to_csv(f"reports/powerbi_{table}.csv", index=False, encoding="utf-8-sig")
    print(f"Exporté : {table} ({len(df)} lignes)")

# Dans Power BI :
# 1. Obtenir les données → Texte/CSV → importer les 6 fichiers
# 2. Gérer les relations → relier les FK automatiquement détectées
# 3. Vue Modèle → vérifier que le schéma ressemble à une étoile
# 4. Créer les mesures DAX
# 5. Construire les visuels
```

---

## 13. DÉMARCHE ÉTAPE PAR ÉTAPE

```
PHASE 1 — CONCEPTION (2-3 jours)
│
├── Étape 1 : Identifier les questions métier
├── Étape 2 : Définir les faits (mesures) et les dimensions
├── Étape 3 : Choisir la granularité de la table de faits
├── Étape 4 : Dessiner le schéma en étoile
└── Étape 5 : Valider avec les parties prenantes métier

PHASE 2 — CONSTRUCTION (3-5 jours)
│
├── Étape 6  : Créer les tables SQL (DDL)
├── Étape 7  : Générer la dimension temps (Python)
├── Étape 8  : Charger les dimensions depuis les sources (ETL)
├── Étape 9  : Charger la table de faits (résolution des clés)
└── Étape 10 : Contrôles qualité post-chargement

PHASE 3 — EXPLOITATION (2-3 jours)
│
├── Étape 11 : Requêtes analytiques de base
├── Étape 12 : Requêtes avancées (CTE, fenêtres, ROLLUP)
├── Étape 13 : Connexion Power BI
├── Étape 14 : Construction du dashboard
└── Étape 15 : Documentation et bibliothèque SQL
```

### Questions clés de la phase de conception

| Question | Mauvaise réponse | Bonne réponse |
|----------|-----------------|---------------|
| Quel est le grain ? | "On verra" | "Une ligne par transaction de vente" |
| Quelles dimensions ? | "Toutes celles qui existent" | "Temps, Client, Produit, Région, Commercial" |
| Quelles mesures ? | "Le CA" | "Montant, Quantité, Marge, Durée, Remise" |
| SCD ou pas ? | "Qu'est-ce que c'est ?" | "Type 2 pour les clients qui changent de région" |
| Granularité temps ? | "Journalier" | "Journalier — puis agréger dans les requêtes" |

---

## 14. MÉTRIQUES UTILISÉES

### Métriques métier calculées sur le schéma

| Métrique | Formule SQL | Type de mesure | Utilité |
|----------|-------------|----------------|---------|
| **CA Total** | `SUM(montant_eur)` | Additive | Chiffre d'affaires global |
| **Marge brute** | `SUM(marge_eur)` | Additive | Rentabilité des ventes |
| **Taux de marge** | `SUM(marge)/SUM(CA)` | Non additive (ratio) | Performance commerciale |
| **Panier moyen** | `SUM(CA) / COUNT(transactions)` | Non additive | Valeur unitaire |
| **Nb clients actifs** | `COUNT(DISTINCT id_client)` | Additive | Étendue du portefeuille |
| **CA par client** | `SUM(CA) / COUNT(DISTINCT clients)` | Non additive | Valeur par client |
| **Taux de remise moyen** | `AVG(remise_pct)` | Non additive | Pression commerciale |
| **CA YTD** | `SUM() OVER PARTITION BY annee` | Semi-additive | Cumul annuel |
| **Variation N-1** | `(CA - LAG(CA,12)) / LAG(CA,12)` | Non additive | Croissance |
| **Part de marché** | `CA région / CA total × 100` | Non additive | Contribution relative |
| **Taux de réalisation objectif** | `CA réalisé / objectif × 100` | Non additive | Performance commerciale |

### Métriques de qualité du schéma en étoile

| Métrique | Description | Valeur cible |
|----------|-------------|-------------|
| **Taux de faits orphelins** | Faits sans correspondance dans une dimension | < 0,1 % |
| **Couverture dimension temps** | % de faits avec id_temps valide | 100 % |
| **Cohérence CA** | Écart entre CA source et CA entrepôt | < 0,01 % |
| **Temps de requête** | Durée des requêtes analytiques courantes | < 3 secondes |
| **Taux de NULL dans les mesures** | Mesures non renseignées | < 1 % |

---

## 15. RÉSULTATS ATTENDUS (SIMULÉS)

> **Rappel :** tous les chiffres sont **hypothétiques et simulés** à des fins pédagogiques.

### Tableau de bord de performance (hypothétique, 2025)

| KPI | Valeur simulée | Variation N-1 | Commentaire |
|-----|----------------|---------------|-------------|
| CA annuel total | 12 750 000 € | +8,3 % | Croissance soutenue |
| Marge brute | 3 825 000 € | +9,1 % | Taux marge : 30 % |
| Nb clients actifs | 342 | +4,6 % | Acquisition positive |
| Panier moyen | 37 280 € | +3,5 % | Montée en gamme |
| Taux remise moyen | 7,2 % | -0,5 pts | Pression prix contenue |
| CA YTD (juin 2025) | 6 120 000 € | +7,8 % | En ligne avec objectif |

### Performance du schéma technique (hypothétique)

| Indicateur | Schéma normalisé | Schéma étoile | Gain |
|-----------|------------------|---------------|------|
| Requête CA par région | 18 secondes | 0,8 seconde | ×22 |
| Nb jointures requête type | 6 | 2 | -67 % |
| Lisibilité SQL | Complexe | Simple | Maintenable |
| Temps de mise en place BI | 2 jours | 2 heures | ×6 |
| Compréhension par les métiers | Faible | Bonne | Adoption |

---

## 16. VALEUR MÉTIER

> **Décision métier rendue possible :** Sans schéma en étoile, produire une analyse "CA par région × trimestre × segment client" nécessite un Data Engineer, 6 jointures, et 2 heures de travail. Avec le schéma en étoile, n'importe quel analyste ou même un manager averti peut glisser-déposer les dimensions dans Power BI et obtenir le résultat en 30 secondes.

| Valeur | Avant | Après | Impact |
|--------|-------|-------|--------|
| **Vitesse d'analyse** | Requêtes de 10-20 min | < 2 secondes | ×10 à ×100 |
| **Accessibilité** | Seuls les DBA savent écrire les requêtes | Self-service Power BI | Démocratisation |
| **Cohérence** | Chaque équipe calcule son propre CA | Un seul entrepôt, une seule définition | Confiance |
| **Historique** | Données effacées ou écrasées dans l'OLTP | Conservées dans l'entrepôt | Analyses rétrospectives |
| **Flexibilité** | Ajouter une dimension = refonte lourde | Ajouter une table = extensible | Agilité |
| **Gouvernance** | Pas de dictionnaire de données | Schéma documenté, versionné | Conformité |

---

## 17. LIMITES DU PROJET

| Limite | Description | Impact | Mitigation |
|--------|-------------|--------|------------|
| **Base SQLite** | SQLite est local et mono-utilisateur | Pas utilisable en production d'équipe | Migrer vers PostgreSQL |
| **ETL manuel** | Le chargement est scripté en Python sans orchestration | Pas de mise à jour automatique | Airflow, dbt, Prefect |
| **SCD non implémenté** | Les changements d'attributs clients ne sont pas historisés | Perte d'historique | SCD Type 2 complet |
| **Pas de partitionnement** | Sur 100M de lignes, les requêtes seront lentes | Problèmes de performance | Partitionnement par annee |
| **Données simulées** | Ne représentent pas un vrai contexte | Résultats non transposables | Données réelles nécessaires |
| **Grain unique** | Un seul grain de fait (transaction) | Pas d'analyse multi-grain | Tables de faits multiples |
| **Pas de sécurité** | Aucun contrôle d'accès par rôle | Données accessibles à tous | Row-Level Security Power BI |

> **Partitionnement :** division d'une grande table en sous-parties physiques selon un critère (ex : une partition par année). Cela accélère les requêtes qui filtrent sur ce critère car SQL ne lit que la partition concernée.

---

## 18. AMÉLIORATIONS POSSIBLES

| Amélioration | Description | Difficulté | Impact |
|-------------|-------------|------------|--------|
| **Migration PostgreSQL** | Vraie base serveur multi-utilisateurs | Faible | Production |
| **SCD Type 2 complet** | Historiser les changements d'attributs clients | Moyenne | Analyse temporelle exacte |
| **Table de faits agrégée** | Pré-agréger par mois pour les requêtes fréquentes | Moyenne | Performances ×10 |
| **dbt** | Versionner et tester les transformations SQL | Moyenne | SQL industriel |
| **Airflow** | Orchestrer les chargements ETL automatiquement | Élevée | Automatisation |
| **Snowflake / BigQuery** | Cloud Data Warehouse pour les gros volumes | Élevée | Scalabilité |
| **Indexation** | Index sur toutes les FK de la table de faits | Faible | Requêtes 5× plus rapides |
| **Row-Level Security** | Restreindre l'accès par région dans Power BI | Moyenne | Gouvernance des données |
| **Tests dbt** | Vérifications automatiques de qualité | Moyenne | Fiabilité du pipeline |
| **Data Catalog** | Documenter le schéma avec un outil comme Amundsen | Élevée | Gouvernance |
| **Slowly Changing Dim 2** | Gérer les changements historiques sur dim_client | Moyenne | Exactitude analytique |
| **Tables de faits multiples** | Ajouter fait_interventions, fait_energie | Faible | Analyses croisées |

> **Apache Airflow :** outil d'orchestration de workflows qui planifie et surveille les pipelines de données. Permet de déclencher automatiquement les chargements ETL selon un calendrier.

> **Data Catalog :** répertoire de toutes les données disponibles dans une organisation, avec leur description, leur propriétaire, leur qualité et leur utilisation. Facilite la gouvernance des données.

---

## 19. ARCHITECTURE GITHUB RECOMMANDÉE

### Nom du dépôt

```
sql-star-schema-analytics
```

### Structure des dossiers

```
sql-star-schema-analytics/
│
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── data_sample/
│   ├── star_schema.db                  ← Base SQLite simulée
│   ├── generate_star_schema.py         ← Script création + chargement complet
│   ├── sources/
│   │   ├── ventes_source.csv           ← Données sources simulées
│   │   ├── clients_source.csv
│   │   └── produits_source.csv
│   └── README_data.md
│
├── sql/
│   ├── 00_ddl/
│   │   ├── create_dimensions.sql       ← Création des tables de dimensions
│   │   ├── create_fait_ventes.sql      ← Création de la table de faits
│   │   └── create_indexes.sql          ← Index sur les FK
│   ├── 01_etl/
│   │   ├── load_dim_temps.sql
│   │   ├── load_dim_client.sql
│   │   └── load_fait_ventes.sql
│   ├── 02_controles_qualite/
│   │   ├── check_orphans.sql           ← Faits sans dimension
│   │   ├── check_coherence_ca.sql
│   │   └── check_dim_temps.sql
│   ├── 03_analytique_base/
│   │   ├── ca_par_region_trimestre.sql
│   │   ├── performance_commerciaux.sql
│   │   └── analyse_produits.sql
│   ├── 04_analytique_avance/
│   │   ├── evolution_mensuelle_n1.sql
│   │   ├── pareto_clients.sql
│   │   ├── rollup_region_trimestre.sql
│   │   └── pivot_ca_mensuel.sql
│   └── 05_vues_powerbi/
│       ├── vue_reporting_commercial.sql
│       └── vue_reporting_region.sql
│
├── notebooks/
│   ├── 01_conception_schema_etoile.ipynb
│   ├── 02_construction_etl.ipynb
│   ├── 03_requetes_analytiques.ipynb
│   ├── 04_analyses_avancees.ipynb
│   └── 05_export_powerbi.ipynb
│
├── src/
│   ├── etl/
│   │   ├── dim_temps_generator.py      ← Génération dimension temps
│   │   ├── dimensions_loader.py        ← Chargement des dimensions
│   │   └── faits_loader.py             ← Chargement de la table de faits
│   ├── quality/
│   │   └── quality_checks.py
│   └── export/
│       └── powerbi_exporter.py
│
├── reports/
│   ├── powerbi_fait_ventes.csv
│   ├── powerbi_dim_temps.csv
│   ├── powerbi_dim_client.csv
│   └── rapport_qualite.md
│
├── figures/
│   ├── schema_etoile.png               ← Diagramme du schéma
│   ├── ca_mensuel_2025.png
│   └── pareto_clients.png
│
├── dashboards/
│   └── performance_commerciale.pbix    ← Dashboard Power BI
│
└── docs/
    ├── schema_etoile_conception.md     ← Documentation de la conception
    ├── dictionnaire_donnees.md         ← Description de chaque colonne
    ├── definition_kpi.md               ← Définition métier des indicateurs
    └── guide_olap_oltp.md              ← Guide pédagogique OLTP vs OLAP
```

---

## 20. README GITHUB COMPLET

```markdown
# SQL Star Schema Analytics
## Entrepôt analytique en étoile pour le pilotage de la performance métier

[![SQL](https://img.shields.io/badge/SQL-SQLite%20%7C%20PostgreSQL-blue)](https://sqlite.org)
[![Python](https://img.shields.io/badge/Python-3.9+-green)](https://python.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Ready-yellow)](https://powerbi.microsoft.com)
[![Schema](https://img.shields.io/badge/Schema-Star%20Schema-orange)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

> **Auteur :** Emmanuel TSAGUE — Data Analyst / Data Scientist  
> **Domaine :** Data Warehousing, Business Intelligence, SQL Analytique  
> **Données :** Entièrement simulées — aucune donnée confidentielle

---

## Objectif

Ce projet démontre la conception et l'exploitation d'un **schéma en étoile** (star schema)
pour transformer des données opérationnelles en entrepôt analytique performant, directement
connecté à Power BI.

---

## Architecture du schéma

```
             DIM_TEMPS
                 │
DIM_CLIENT ─── FAIT_VENTES ─── DIM_PRODUIT
                 │
DIM_REGION ──── │ ──── DIM_COMMERCIAL
```

| Table | Type | Lignes (simulées) | Description |
|-------|------|------------------|-------------|
| `fait_ventes` | Faits | ~50 000 | Transactions de vente |
| `dim_temps` | Dimension | 2 557 | Calendrier 2020-2026 |
| `dim_client` | Dimension | 500 | Attributs clients |
| `dim_produit` | Dimension | 50 | Catalogue produits |
| `dim_region` | Dimension | 13 | Régions françaises |
| `dim_commercial` | Dimension | 20 | Équipe commerciale |

---

## Concepts démontrés

### Modélisation
- Schéma en étoile vs base normalisée
- Grain de la table de faits
- Dimension temps complète (jour → trimestre → année)
- Mesures additives vs non additives
- SCD Type 2 (gestion des changements)
- Clés surrogates

### SQL Analytique
- Requêtes multi-dimensions (2 jointures)
- CTE structurées pour la lisibilité
- Fonctions fenêtres : `RANK`, `LAG`, `SUM OVER`, `PARTITION BY`
- YTD, glissement 12 mois, comparaison N-1
- ROLLUP et agrégations multi-niveaux
- Pivot SQL (lignes → colonnes)
- Détection d'anomalies statistiques (Z-score)

---

## Résultats (hypothétiques — simulés)

- Requête CA multi-dimension : **0,8 s** vs 18 s sur base normalisée
- 15 requêtes analytiques documentées et réutilisables
- Dashboard Power BI connecté directement au schéma

---

## Installation

```bash
git clone https://github.com/emmanuel-tsague/sql-star-schema-analytics.git
cd sql-star-schema-analytics
pip install -r requirements.txt
python data_sample/generate_star_schema.py
```

---

## Utilisation

```python
import sqlite3, pandas as pd
conn = sqlite3.connect("data_sample/star_schema.db")

# CA par région et trimestre
df = pd.read_sql_query(
    open("sql/03_analytique_base/ca_par_region_trimestre.sql").read(), conn
)
print(df.head(10))
```

---

## Avertissement

> Données **entièrement simulées** à des fins pédagogiques.
> Aucune organisation, aucun client, aucune donnée confidentielle.

---

*Portfolio Data Science — Emmanuel TSAGUE*
```

---

## 21. VERSION COURTE POUR CV

### Phrase CV Data Engineer / Data Analyst (complète)

> Conception et exploitation d'un schéma en étoile (star schema) analytique : dimension temps enrichie, table de faits multi-dimensionnelle, ETL Python (résolution de clés surrogates, SCD Type 2), SQL analytique avancé (ROLLUP, fonctions fenêtres, Pareto, pivot), mesures additives vs non additives, connexion Power BI native — SQLite, PostgreSQL, Python, pandas.

### Phrase CV condensée (1 ligne)

> Star Schema analytique : dimension temps, table de faits, ETL Python, SQL avancé (ROLLUP, LAG, RANK), Power BI — Data Warehousing.

### Bloc "Projets" du CV

```
PROJET — SQL Analytique & Modélisation en Étoile | Portfolio Data | 2025-2026
──────────────────────────────────────────────────────────────────────────────
• Conception d'un schéma en étoile : 1 table de faits + 5 dimensions
• Génération complète de la dimension temps 2020-2026 (Python)
• ETL Python : extraction, résolution des clés surrogates, contrôles qualité
• SQL analytique : ROLLUP, fenêtres (LAG/RANK/SUM OVER), Pareto, pivot
• Analyse OLAP : YTD, glissement 12 mois, comparaison N-1, détection anomalies
• Connexion Power BI native via schéma en étoile + mesures DAX
• Outils : SQL (SQLite / PostgreSQL), Python, pandas, Power BI
```

---

## 22. VERSION ORALE POUR ENTRETIEN

### Script (2-3 minutes)

> **Question :** "Qu'est-ce qu'un schéma en étoile et pourquoi l'utiliser ?"

---

**[30 secondes — Problème]**

"Dans beaucoup d'organisations, les données transactionnelles sont dans des bases normalisées — SAP, CRM, GMAO — qui sont optimisées pour les opérations quotidiennes, pas pour l'analyse. Pour croiser région × produit × trimestre sur 3 ans, il faut 6 jointures, 20 minutes, et souvent seul le DBA peut le faire. Le schéma en étoile résout ça."

**[40 secondes — Le schéma en étoile]**

"Le principe est simple : au centre, une table de faits qui contient les mesures qu'on veut analyser — montant, quantité, marge. Autour, des tables de dimensions qui contiennent les attributs descriptifs — client, produit, région, temps. Chaque dimension est reliée à la table de faits par une clé. La dimension temps est particulière : elle pré-calcule tous les attributs temporels — jour, mois, trimestre, année, week-end, férié — pour éviter des calculs répétés dans chaque requête."

**[40 secondes — SQL et résultats]**

"Sur ce schéma, les requêtes analytiques complexes ne nécessitent que 2 ou 3 jointures au lieu de 6. J'ai implémenté des analyses avancées : ROLLUP pour les sous-totaux automatiques, LAG pour les comparaisons N-1, SUM OVER PARTITION pour les glissements 12 mois, et une analyse de Pareto pour identifier les clients qui font 80 % du CA. Les résultats montrent un gain de performance de l'ordre de ×20 sur les requêtes analytiques courantes."

**[30 secondes — Power BI et valeur]**

"L'intérêt final est Power BI : quand on lui donne un schéma en étoile, il l'exploite nativement — ses mesures DAX correspondent exactement à notre modèle, et le self-service BI devient possible pour les équipes métier sans intervention technique."

**[20 secondes — Limites]**

"Les limites : SQLite est pour le portfolio, pas pour la production. En entreprise, on migrerait vers PostgreSQL ou directement BigQuery ou Snowflake, avec dbt pour versionner les transformations."

---

### Phrases clés à retenir

- "La dimension temps est la colonne vertébrale de tout schéma en étoile — on ne fait jamais de calcul de date dans les requêtes, tout est pré-calculé dans la dimension."
- "Un fait est une mesure additive : on peut l'additionner. Une remise en pourcentage n'est pas additive : on l'agrège avec AVG, pas SUM."
- "Le grain de la table de faits est la décision la plus importante — une ligne par transaction, pas une ligne par mois."
- "Power BI et le schéma en étoile sont faits l'un pour l'autre — le moteur VertiPaq de Power BI est un moteur OLAP."

---

## 23. VERSION PORTFOLIO LONGUE

### Fiche projet complète

---

#### RÉSUMÉ EXÉCUTIF

Ce projet conçoit et exploite un entrepôt de données analytique basé sur un schéma en étoile, pour piloter la performance commerciale d'une organisation. À partir de données simulées, il démontre l'intégralité du cycle : conception du modèle, génération de la dimension temps, ETL Python avec résolution de clés surrogates, SQL analytique avancé (ROLLUP, fonctions fenêtres, détection d'anomalies), et connexion Power BI.

---

#### COMPÉTENCES DATA WAREHOUSING DÉMONTRÉES

**Modélisation :**
Schéma en étoile · Table de faits · Tables de dimensions · Grain · Clé surrogate · Mesures additives/non-additives · SCD Type 2 · Dimension temps

**ETL Python :**
Extraction CSV · Résolution de clés surrogates · Gestion des orphelins · Contrôles post-chargement

**SQL OLAP :**
`ROLLUP` · `CUBE` · `GROUPING SETS` · `LAG` · `LEAD` · `RANK OVER PARTITION` · YTD · Glissement 12 mois · Pivot · Pareto · Détection d'anomalies Z-score

**Business Intelligence :**
Connexion Power BI · Mesures DAX · Self-service BI · Row-Level Security

---

#### TRANSFÉRABILITÉ

| Contexte | Application directe |
|---------|---------------------|
| **EDF / Enedis** | Fait consommations, dim_compteur, dim_client, dim_temps, dim_zone — reporting énergétique multi-dimensional |
| **Maintenance industrielle** | Fait interventions, dim_équipement, dim_technicien, dim_site — pilotage GMAO |
| **Commercial** | Fait ventes, dim_client, dim_produit, dim_commercial — CRM analytique |
| **Finance** | Fait paiements, dim_contrat, dim_client — suivi encours et impayés |
| **Collectivité** | Fait budgets, dim_service, dim_programme — pilotage budgétaire |

---

## 24. POST LINKEDIN PROFESSIONNEL

---

**Pourquoi votre reporting Power BI est lent ? Probablement parce que le modèle de données est mal conçu.**

La plupart des tableaux de bord Power BI sous-performants ont un point commun : les données sont organisées comme dans la base transactionnelle — normalisées, avec 6-8 tables jointes entre elles.

Power BI n'est pas fait pour ça.

Power BI est fait pour le **schéma en étoile** : une table de faits au centre, des tables de dimensions autour.

J'ai construit un cas d'usage complet qui démontre la différence :

**Schéma normalisé → schéma en étoile :**
- Requêtes analytiques : de 18 secondes à 0,8 seconde (simulé)
- Jointures nécessaires : de 6 à 2
- Accessibilité Power BI : de "seul le DBA peut" à "self-service pour les managers"

**Ce que le projet couvre :**

📐 Conception du modèle : grain, dimensions, mesures additives vs non additives

⏱️ Dimension temps complète : jour, semaine, mois, trimestre, année, week-end, ferié — pré-calculés une fois pour toujours

🔧 ETL Python : extraction des sources, résolution des clés surrogates, gestion des orphelins

📊 SQL analytique avancé : ROLLUP, LAG pour la comparaison N-1, SUM OVER pour les glissements, Pareto pour identifier les 20 % de clients qui font 80 % du CA

⚡ Connexion Power BI native : le schéma en étoile est le modèle natif de Power BI

Un schéma bien pensé à la conception évite des mois de problèmes de performance en production.

---

`#DataWarehouse` `#StarSchema` `#SQL` `#PowerBI` `#DataEngineering` `#OLAP` `#BusinessIntelligence` `#DataAnalyst` `#ETL` `#dbt`

---

## 25. QUESTIONS D'ENTRETIEN AVEC RÉPONSES

**Q1 : Quelle est la différence entre un schéma en étoile et un schéma en flocon ?**

> Le schéma en étoile a des dimensions dénormalisées — une seule table par dimension, même si elle contient des hiérarchies (catégorie et famille sont dans la même table dim_produit). Le schéma en flocon normalise les dimensions en sous-tables (dim_produit → dim_categorie → dim_famille). Le schéma en étoile est plus simple à interroger (moins de jointures) et plus adapté à Power BI. Le schéma en flocon économise de l'espace disque mais complexifie les requêtes. Dans la pratique, Power BI recommande le schéma en étoile.

**Q2 : Qu'est-ce que le grain d'une table de faits et pourquoi est-ce critique ?**

> Le grain définit ce que représente chaque ligne de la table de faits. "Une ligne par transaction" est un grain fin. "Une ligne par client par mois" est un grain agrégé. Le choix du grain est la décision la plus importante de la modélisation. Un grain trop agrégé empêche des analyses détaillées. Un grain trop fin rend la table énorme. En règle générale, on choisit le grain le plus fin possible (transactionnel) et on agrège dans les requêtes.

**Q3 : Qu'est-ce qu'une clé surrogate et pourquoi l'utiliser plutôt que la clé naturelle ?**

> Une clé surrogate est un entier généré automatiquement, sans signification métier (1, 2, 3…). La clé naturelle est l'identifiant du système source (code client "CLI-0042"). On utilise la clé surrogate pour : gérer les SCD Type 2 (un même client peut avoir plusieurs versions avec des ids différents), éviter les problèmes si la clé naturelle change dans la source, et améliorer les performances des jointures (entier < texte).

**Q4 : Qu'est-ce qu'une mesure additive, semi-additive et non additive ? Donnez des exemples.**

> Additive : peut être sommée selon toutes les dimensions. Le montant de vente est additif — on peut additionner par client, par région, par mois, tout est cohérent. Semi-additive : peut être sommée selon certaines dimensions mais pas selon le temps. Un stock est additif par produit (stock total = somme des stocks), mais pas additif dans le temps (stock au 31/12 ≠ somme des stocks mensuels — on utilise la dernière valeur). Non additive : ne peut jamais être sommée directement. Un taux de remise de 10 % + 20 % ≠ 30 %. On utilise une moyenne pondérée ou un ratio.

**Q5 : Qu'est-ce que le SCD Type 2 et quand l'utiliser ?**

> SCD (Slowly Changing Dimension) gère les changements d'attributs dans les dimensions. Type 1 : on écrase l'ancienne valeur par la nouvelle (perte de l'historique). Type 2 : on crée une nouvelle ligne avec une date de début de validité, et on marque l'ancienne ligne comme "plus courante" (conservation complète de l'historique). On utilise le Type 2 quand l'analyse historique a du sens : si un client change de région en 2024, ses ventes de 2023 doivent toujours apparaître dans son ancienne région pour les analyses rétrospectives.

**Q6 : Qu'est-ce que ROLLUP en SQL et quand l'utiliser ?**

> ROLLUP est une extension de GROUP BY qui calcule automatiquement les sous-totaux selon une hiérarchie. `GROUP BY ROLLUP(region, trimestre)` produit : les totaux par région×trimestre, les sous-totaux par région (toutes trimestres), et le total général. Cela évite d'écrire plusieurs requêtes UNION pour obtenir les différents niveaux d'agrégation. Très utile pour les tableaux de bord financiers avec lignes de totaux.

**Q7 : Pourquoi la dimension temps est-elle spéciale dans un schéma en étoile ?**

> La dimension temps est la dimension universelle — presque toutes les analyses incluent une dimension temporelle. Elle est spéciale parce qu'on la génère entièrement en dehors des sources (on génère toutes les dates d'une plage, avec tous leurs attributs pré-calculés : mois, trimestre, année, week-end, férié). Cela permet d'écrire `WHERE dt.trimestre = 'T1'` au lieu de calculer le trimestre à partir de la date dans chaque requête. C'est une optimisation fondamentale.

**Q8 : Comment gérer un fait orphelin (fait sans dimension correspondante) ?**

> Un fait orphelin est une ligne de la table de faits dont la clé étrangère ne correspond à aucune ligne dans la dimension. La bonne pratique est de créer dans chaque dimension une ligne "Inconnu" ou "Non renseigné" avec un id = -1 ou 0. Lors du chargement ETL, les faits dont la dimension est introuvable reçoivent cet id spécial au lieu d'être exclus. Cela évite de perdre des données et permet de quantifier ce qui est non renseigné.

**Q9 : Quelle est la différence entre le Data Warehouse et le Data Lake ?**

> Le Data Warehouse est structuré, organisé selon un schéma défini (étoile, flocon), optimisé pour les requêtes analytiques SQL rapides. Les données y sont transformées et validées. Le Data Lake est un stockage brut de toutes les données dans leur format d'origine (CSV, JSON, logs, images). Il n'y a pas de schéma imposé à la création. L'approche moderne (Data Lakehouse) combine les deux : stockage brut dans le lac, transformé via dbt vers un entrepôt analytique.

**Q10 : Pourquoi le schéma en étoile est-il optimal pour Power BI ?**

> Power BI utilise en interne le moteur VertiPaq, qui est un moteur OLAP optimisé pour les schémas en étoile. Quand on lui donne un schéma en étoile, il : détecte automatiquement les relations entre tables, permet le filtrage croisé (slicer sur une dimension filtre tous les visuels), compresse efficacement les colonnes de dimension, et calcule les mesures DAX rapidement. Un schéma normalisé dans Power BI oblige à créer des relations complexes et ralentit considérablement le moteur.

---

## 26. COMPÉTENCES DÉMONTRÉES

| Compétence | Preuve dans le projet | Valeur pour l'entreprise | Phrase CV |
|-----------|----------------------|--------------------------|-----------|
| **Modélisation en étoile** | Conception de 1 fait + 5 dimensions | Foundation du BI d'entreprise | "Conception de schémas en étoile pour entrepôts analytiques" |
| **Data Warehousing** | Distinction OLTP/OLAP, grain, SCD | Architecture Data solide | "Architecture Data Warehouse : étoile, flocon, SCD" |
| **ETL Python** | Extraction, transformation, chargement | Automatisation du pipeline data | "Développement ETL Python : extraction, transformation, chargement" |
| **Dimension temps** | Génération calendrier complet enrichi | Analyses temporelles sans effort | "Génération et exploitation de dimension temps analytique" |
| **SQL OLAP avancé** | ROLLUP, CUBE, fenêtres, pivot | Reporting multidimensionnel | "SQL analytique OLAP : ROLLUP, fonctions fenêtres, pivot" |
| **Clés surrogates** | Résolution des FK dans l'ETL | Intégrité référentielle | "Gestion de clés surrogates dans les pipelines ETL" |
| **Mesures additives** | Classification des mesures du schéma | Exactitude des agrégations | "Distinction mesures additives/non-additives en Data Warehouse" |
| **Power BI** | Connexion native schéma étoile | Self-service BI accessible | "Modèle Power BI natif sur schéma en étoile" |
| **DAX** | Équivalences SQL→DAX documentées | Mesures Power BI performantes | "Mesures DAX alignées sur modèle dimensionnel" |
| **Python** | Génération dim_temps, ETL, export | Automatisation complète | "Automatisation ETL Python pour Data Warehouse" |
| **GitHub** | Schéma documenté, versionné | Traçabilité, collaboration | "Modèle dimensionnel versionné et documenté sur GitHub" |
| **Documentation** | Dictionnaire données, définition KPI | Gouvernance, onboarding | "Documentation métier du Data Warehouse" |

---

## 27. TABLEAU COMPÉTENCE / PREUVE / VALEUR / PHRASE CV

(Voir section 26 ci-dessus — tableau complet)

### Résumé condensé

```
COMPÉTENCES CLÉS — SQL ANALYTIQUE & STAR SCHEMA
──────────────────────────────────────────────────────────────────────────────
Architecture  : Star Schema · Snowflake · Grain · Fact Table · Dimensions
Modélisation  : Clés surrogates · SCD Type 1/2 · Mesures additives / non additives
Dimension temps: Pré-calcul attributs · Jour/Semaine/Mois/Trimestre/Année/Férié
ETL Python    : Extraction · Résolution FK · Orphelins · Contrôles post-load
SQL OLAP      : ROLLUP · CUBE · GROUPING SETS · LAG · RANK · SUM OVER
Analytique    : YTD · Glissement 12m · Comparaison N-1 · Pareto · Z-score
BI            : Power BI · DAX · VertiPaq · Self-service BI
Outils        : SQLite · PostgreSQL · Python · pandas · Power BI · dbt (notion)
```

---

## 28. CONSEILS POUR PUBLIER SUR GITHUB

### Checklist avant publication

- [ ] **Diagramme du schéma** : inclure une image PNG du schéma en étoile dans le README — c'est le premier élément que regarde un recruteur
- [ ] **Script de génération complet** : `generate_star_schema.py` crée et peuple toute la base en une commande
- [ ] **Requêtes SQL une par fichier** : ne pas mettre toutes les requêtes dans un seul fichier monolithique
- [ ] **Headers SQL standardisés** : objectif, tables, grain, filtres pour chaque requête
- [ ] **Données simulées uniquement** : vérifier qu'aucun nom réel n'apparaît
- [ ] **Notebooks propres et commentés** : un notebook par phase (conception, ETL, analytique, Power BI)
- [ ] **Dictionnaire de données** : expliquer chaque colonne de chaque table
- [ ] **Différencier les mesures** : documenter quelles mesures sont additives, semi-additives, non additives

### Comment présenter le schéma dans le README

```markdown
## Schéma en étoile

![Schéma en étoile](figures/schema_etoile.png)

| Table | Type | Grain / Description |
|-------|------|---------------------|
| `fait_ventes` | Faits | 1 ligne par transaction de vente |
| `dim_temps` | Dimension | 1 ligne par jour (2020-2026) |
| `dim_client` | Dimension | 1 ligne par client (version courante) |
| `dim_produit` | Dimension | 1 ligne par produit du catalogue |
| `dim_region` | Dimension | 1 ligne par région |
| `dim_commercial` | Dimension | 1 ligne par commercial |
```

---

## ANNEXE — ENCADRÉS DE SYNTHÈSE

---

> **À retenir — La règle des 3 questions de conception**
> Avant de créer une table dans le schéma en étoile, répondre à : (1) Est-ce un fait (mesure numérique qu'on agrège) ou une dimension (attribut qui sert à filtrer/regrouper) ? (2) Quel est le grain — que représente exactement une ligne ? (3) Cette mesure est-elle additive ? Si oui, SUM. Si non, AVG ou ratio. Ces 3 questions évitent 90 % des erreurs de modélisation.

---

> **Erreur fréquente — Mettre trop de colonnes dans la table de faits**
> Une erreur classique est de mettre les libellés (nom du client, nom du produit) dans la table de faits pour "simplifier les jointures". C'est une mauvaise pratique : cela dénormalise la table de faits, crée de la redondance, et ralentit les requêtes. Les libellés appartiennent aux dimensions. La table de faits ne contient QUE des clés étrangères et des mesures numériques.

---

> **Décision métier rendue possible — Le self-service BI**
> Sans schéma en étoile, chaque nouveau rapport nécessite un Data Engineer ou un analyste SQL. Avec un schéma en étoile bien conçu dans Power BI, un manager peut glisser-déposer `dim_region[region]` et `fait_ventes[montant_eur]` pour obtenir un graphique CA par région en 10 secondes, sans écrire une seule ligne de SQL.

---

> **Pourquoi ce choix technique ? — Dimension temps pré-calculée**
> On aurait pu calculer le mois et le trimestre à la volée dans chaque requête avec `STRFTIME('%m', date)`. Mais cela serait recalculé à chaque exécution de chaque requête. La dimension temps pré-calcule ces attributs UNE SEULE FOIS. Sur 50 millions de transactions et 100 requêtes par jour, c'est un gain de performance considérable. De plus, les attributs comme "est_jour_ferie" ou "saison" sont impossibles à calculer à la volée sans une table de référence.

---

> **À retenir — Schéma étoile et schéma flocon dans Power BI**
> Power BI documente officiellement de préférer le schéma en étoile. Pourquoi ? Parce que chaque relation supplémentaire dans un schéma en flocon ralentit le moteur VertiPaq. "Flattenez" vos dimensions — intégrez catégorie et famille directement dans dim_produit plutôt que de créer dim_categorie et dim_famille séparées. Le gain de performance justifie la redondance de stockage.

---

*Fin du document — Emmanuel TSAGUE — Portfolio Data Science — SQL Analytique & Modélisation en Étoile*

---

**Mots-clés pour le référencement :**  
star schema, schéma en étoile, data warehouse, OLAP, OLTP, table de faits, dimension temps, SCD Type 2, clé surrogate, ETL Python, SQL analytique, ROLLUP, fonctions fenêtres, LAG, RANK, Power BI, DAX, VertiPaq, Business Intelligence, Data Engineering, dbt, Emmanuel TSAGUE
