"""
visualisation.py
----------------
Graphiques pour l'analyse Social Media FreshBox.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np

plt.rcParams.update({"font.family": "sans-serif", "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 120})

COULEURS = {"Instagram": "#E1306C", "TikTok": "#010101", "LinkedIn": "#0A66C2"}
PALETTE = ["#E1306C", "#010101", "#0A66C2", "#F7971E", "#42A5F5"]


def plot_evolution_abonnes(df, save_path=None):
    evol = df.groupby(["mois", "reseau"])["nouveaux_abonnes"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(12, 5))
    for reseau, color in COULEURS.items():
        data = evol[evol["reseau"] == reseau]
        ax.plot(data["mois"], data["nouveaux_abonnes"], marker="o", label=reseau,
                color=color, linewidth=2.5, markersize=7)
    ax.set_title("📈 Évolution des nouveaux abonnés par réseau (Jan–Mar 2024)", fontsize=13, fontweight="bold", pad=15)
    ax.set_xlabel("Mois", fontsize=11)
    ax.set_ylabel("Nouveaux abonnés", fontsize=11)
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_engagement_contenu(df, save_path=None):
    eng = df.groupby(["reseau", "type_contenu"])["taux_engagement"].mean().reset_index()
    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(df["type_contenu"].unique()))
    types = df["type_contenu"].unique()
    width = 0.25
    for i, (reseau, color) in enumerate(COULEURS.items()):
        vals = [eng[(eng["reseau"] == reseau) & (eng["type_contenu"] == t)]["taux_engagement"].values
                for t in types]
        vals = [v[0] if len(v) > 0 else 0 for v in vals]
        bars = ax.bar(x + i * width, vals, width, label=reseau, color=color, alpha=0.85)
    ax.set_xticks(x + width)
    ax.set_xticklabels(types)
    ax.set_ylabel("Taux d'engagement moyen (%)", fontsize=11)
    ax.set_title("🎯 Taux d'engagement par type de contenu et réseau", fontsize=13, fontweight="bold", pad=15)
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_heatmap_jours_heures(df, save_path=None):
    ordre_jours = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
    pivot = df.groupby(["jour_semaine", "heure_publication"])["taux_engagement"].mean().unstack(fill_value=0)
    pivot = pivot.reindex([j for j in ordre_jours if j in pivot.index])
    fig, ax = plt.subplots(figsize=(13, 6))
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="RdYlGn", linewidths=0.5,
                linecolor="#E0E0E0", ax=ax, cbar_kws={"label": "Taux engagement (%)"})
    ax.set_title("🗓️ Meilleurs jours et heures pour publier (taux d'engagement %)", fontsize=13, fontweight="bold", pad=15)
    ax.set_xlabel("Heure de publication", fontsize=11)
    ax.set_ylabel("Jour de la semaine", fontsize=11)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_budget_performance(df, save_path=None):
    budget = df.groupby("reseau").agg(budget_total=("budget_euros", "sum"),
                                       conversions_total=("conversions", "sum"),
                                       cpc_moyen=("cpc", "mean")).reset_index()
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    colors = [COULEURS[r] for r in budget["reseau"]]

    axes[0].bar(budget["reseau"], budget["budget_total"], color=colors, alpha=0.85)
    axes[0].set_title("Budget total (€)", fontweight="bold")
    axes[0].set_ylabel("Euros")

    axes[1].bar(budget["reseau"], budget["conversions_total"], color=colors, alpha=0.85)
    axes[1].set_title("Conversions totales", fontweight="bold")
    axes[1].set_ylabel("Nombre")

    axes[2].bar(budget["reseau"], budget["cpc_moyen"], color=colors, alpha=0.85)
    axes[2].set_title("CPC moyen (€)", fontweight="bold")
    axes[2].set_ylabel("€ par clic")

    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle("💰 Budget vs Performance par réseau", fontsize=13, fontweight="bold")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()


def plot_top_themes(df, save_path=None):
    themes = df.groupby("theme")["engagements"].mean().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(themes.index, themes.values, color=PALETTE[:len(themes)], alpha=0.85)
    for bar, val in zip(bars, themes.values):
        ax.text(bar.get_width() + 20, bar.get_y() + bar.get_height() / 2,
                f"{val:.0f}", va="center", fontsize=10)
    ax.set_xlabel("Engagements moyens", fontsize=11)
    ax.set_title("🏆 Thèmes de contenu les plus engageants", fontsize=13, fontweight="bold", pad=15)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
    plt.show()
