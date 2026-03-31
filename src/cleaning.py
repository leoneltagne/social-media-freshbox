"""
cleaning.py
-----------
Nettoyage et préparation des données Social Media.
"""

import pandas as pd
import numpy as np


def afficher_resume(df):
    print("=" * 55)
    print(f"📋 Dimensions   : {df.shape[0]} lignes × {df.shape[1]} colonnes")
    print(f"📅 Période      : {df['date'].min().date()} → {df['date'].max().date()}")
    print(f"📱 Réseaux      : {', '.join(df['reseau'].unique())}")
    print(f"💰 Budget total : {df['budget_euros'].sum():.0f} €")
    print("=" * 55)


def nettoyer_donnees(df):
    df = df.copy()
    avant = len(df)
    df = df.drop_duplicates()
    print(f"✅ Doublons supprimés : {avant - len(df)}")
    df["taux_conversion"] = (df["conversions"] / df["clics"].replace(0, np.nan) * 100).round(2)
    df["cout_par_conversion"] = (df["budget_euros"] / df["conversions"].replace(0, np.nan)).round(2)
    df["roi_estime"] = ((df["conversions"] * 35 - df["budget_euros"]) / df["budget_euros"] * 100).round(1)
    print(f"✅ Nettoyage terminé — {len(df)} publications valides")
    return df
