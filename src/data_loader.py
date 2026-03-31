"""
data_loader.py
--------------
Génération du dataset de campagne Social Media pour FreshBox.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generer_dataset_social_media(n=1500, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    reseaux = ["Instagram", "TikTok", "LinkedIn"]
    types_contenu = ["Vidéo", "Image", "Carrousel", "Story", "Reel"]
    themes = ["Recette", "Promotion", "Témoignage client", "Coulisses", "Produit"]
    jours = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]

    # Budgets par réseau (en euros)
    budget_reseau = {"Instagram": 45, "TikTok": 30, "LinkedIn": 60}

    # Taux d'engagement moyen par réseau
    engagement_base = {"Instagram": 0.045, "TikTok": 0.072, "LinkedIn": 0.028}

    # Performance par type de contenu
    perf_contenu = {"Vidéo": 1.4, "Reel": 1.6, "Carrousel": 1.2, "Image": 1.0, "Story": 0.9}

    date_debut = datetime(2024, 1, 1)
    date_fin = datetime(2024, 3, 31)
    delta = (date_fin - date_debut).days

    rows = []
    for i in range(n):
        reseau = random.choice(reseaux)
        type_c = random.choice(types_contenu)
        theme = random.choice(themes)
        date = date_debut + timedelta(days=random.randint(0, delta))
        jour = jours[date.weekday()]
        heure = random.choice([8, 9, 12, 13, 17, 18, 19, 20, 21])

        # Impressions selon le réseau
        impressions = int(np.random.normal(
            {"Instagram": 8000, "TikTok": 15000, "LinkedIn": 3000}[reseau],
            {"Instagram": 3000, "TikTok": 7000, "LinkedIn": 1000}[reseau]
        ))
        impressions = max(500, impressions)

        # Taux d'engagement
        taux_eng = engagement_base[reseau] * perf_contenu[type_c] * np.random.uniform(0.7, 1.3)
        engagements = int(impressions * taux_eng)

        # Clics et conversions
        clics = int(engagements * np.random.uniform(0.1, 0.3))
        conversions = int(clics * np.random.uniform(0.02, 0.08))

        # Budget et coûts
        budget = budget_reseau[reseau] * np.random.uniform(0.8, 1.2)
        cpc = round(budget / max(clics, 1), 2)
        cpm = round((budget / impressions) * 1000, 2)

        # Abonnés gagnés
        nouveaux_abonnes = int(np.random.normal(
            {"Instagram": 25, "TikTok": 60, "LinkedIn": 8}[reseau], 10
        ))
        nouveaux_abonnes = max(0, nouveaux_abonnes)

        rows.append({
            "id": i + 1,
            "date": date.strftime("%Y-%m-%d"),
            "reseau": reseau,
            "type_contenu": type_c,
            "theme": theme,
            "jour_semaine": jour,
            "heure_publication": heure,
            "impressions": impressions,
            "engagements": engagements,
            "taux_engagement": round(taux_eng * 100, 2),
            "clics": clics,
            "conversions": conversions,
            "budget_euros": round(budget, 2),
            "cpc": cpc,
            "cpm": cpm,
            "nouveaux_abonnes": nouveaux_abonnes,
        })

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df["mois"] = df["date"].dt.to_period("M").astype(str)
    df["semaine"] = df["date"].dt.isocalendar().week.astype(int)
    return df


def charger_donnees(chemin=None):
    if chemin:
        return pd.read_csv(chemin, parse_dates=["date"])
    print("ℹ️  Génération du dataset FreshBox Social Media...")
    return generer_dataset_social_media()
