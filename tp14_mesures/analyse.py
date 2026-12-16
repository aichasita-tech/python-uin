"""Analyse de la qualité de l'internet mobile à Niamey, du 2 au 8 novembre 2026."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

FICHIER_MESURES = Path("mesures.csv")
SEUIL_DEGRADE = 2.0  # Mbit/s : en dessous, la mesure est dite « dégradée »
NOMBRE_HEURES_CHARGEES = 4


def charger(chemin: Path) -> pd.DataFrame:
    """Charge le fichier des mesures ; la colonne instant est convertie en date."""
    return pd.read_csv(chemin, sep=";", parse_dates=["instant"])


def afficher_controle(mesures: pd.DataFrame) -> None:
    """Affiche les dimensions, les types, les valeurs manquantes et les doublons."""
    print(f"Dimensions : {mesures.shape[0]} lignes, {mesures.shape[1]} colonnes")
    print("Types des colonnes :")
    print(mesures.dtypes.to_string())
    print("Valeurs manquantes par colonne :")
    print(mesures.isna().sum().to_string())
    print(f"Lignes en double : {mesures.duplicated().sum()}")


def nettoyer(mesures: pd.DataFrame) -> pd.DataFrame:
    """Supprime les doublons et les lignes sans débit.

    On conserve les lignes sans latence : elles ont un débit valable, et les
    moyennes et médianes de pandas ignorent déjà les valeurs manquantes. Les
    supprimer ferait perdre des mesures de débit sans aucun bénéfice.
    """
    return mesures.drop_duplicates().dropna(subset=["debit"])


def debit_par_operateur(mesures: pd.DataFrame) -> pd.DataFrame:
    """Renvoie le débit moyen et médian de chaque opérateur, du meilleur au moins bon."""
    resume = mesures.groupby("operateur").agg(
        moyen=("debit", "mean"), median=("debit", "median")
    )
    return resume.sort_values("moyen", ascending=False).round(2)


def latence_mediane_par_quartier(mesures: pd.DataFrame) -> pd.Series:
    """Renvoie la latence médiane de chaque quartier, de la plus faible à la plus forte."""
    return mesures.groupby("quartier")["latence"].median().sort_values()


def tableau_croise(mesures: pd.DataFrame) -> pd.DataFrame:
    """Renvoie le débit moyen : les quartiers en lignes, les opérateurs en colonnes."""
    return mesures.pivot_table(
        index="quartier", columns="operateur", values="debit", aggfunc="mean"
    ).round(2)


def quartier_ecart_maximal(croise: pd.DataFrame) -> tuple[str, float]:
    """Renvoie le quartier où l'écart entre meilleur et moins bon opérateur est le plus grand."""
    ecarts = croise.max(axis=1) - croise.min(axis=1)
    return str(ecarts.idxmax()), round(float(ecarts.max()), 2)


def taux_degrades(mesures: pd.DataFrame) -> pd.Series:
    """Renvoie, pour chaque opérateur, le pourcentage de mesures dégradées.

    Une mesure est dégradée quand le débit est inférieur à SEUIL_DEGRADE.
    """
    degradees = mesures["debit"] < SEUIL_DEGRADE
    return (degradees.groupby(mesures["operateur"]).mean() * 100).round(1)


def debit_par_heure(mesures: pd.DataFrame) -> pd.Series:
    """Renvoie le débit moyen selon l'heure de la journée, tous opérateurs confondus."""
    return mesures.groupby(mesures["instant"].dt.hour)["debit"].mean().round(2)


def heures_chargees(par_heure: pd.Series) -> list[int]:
    """Renvoie les heures où le débit moyen est le plus bas, dans l'ordre."""
    plus_basses = par_heure.nsmallest(NOMBRE_HEURES_CHARGEES)
    return sorted(int(heure) for heure in plus_basses.index)


def tracer_debit_par_operateur(mesures: pd.DataFrame, chemin: Path) -> None:
    """Enregistre le diagramme à barres du débit moyen par opérateur."""
    moyennes = mesures.groupby("operateur")["debit"].mean().sort_values(ascending=False)
    figure, axes = plt.subplots(figsize=(7, 4.5))
    axes.bar(moyennes.index, moyennes.to_numpy(), color="#2f6f8f")
    axes.set_title("Débit moyen par opérateur (2 au 8 novembre 2026)")
    axes.set_xlabel("Opérateur")
    axes.set_ylabel("Débit moyen (Mbit/s)")
    figure.tight_layout()
    figure.savefig(chemin, dpi=150)
    plt.close(figure)


def tracer_debit_par_heure(mesures: pd.DataFrame, chemin: Path) -> None:
    """Enregistre les courbes du débit moyen selon l'heure, une courbe par opérateur."""
    croise = mesures.assign(heure=mesures["instant"].dt.hour).pivot_table(
        index="heure", columns="operateur", values="debit", aggfunc="mean"
    )
    figure, axes = plt.subplots(figsize=(8, 4.5))
    croise.plot(ax=axes, marker="o")
    axes.set_title("Débit moyen selon l'heure de la journée")
    axes.set_xticks(range(6, 24, 2))
    axes.set_xlabel("Heure de la journée (h)")
    axes.set_ylabel("Débit moyen (Mbit/s)")
    axes.legend(title="Opérateur")
    figure.tight_layout()
    figure.savefig(chemin, dpi=150)
    plt.close(figure)


def main() -> None:
    """Affiche les réponses dans l'ordre des questions et écrit les deux graphiques."""
    brutes = charger(FICHIER_MESURES)

    print("=== Partie A : charger et contrôler ===")
    afficher_controle(brutes)
    mesures = nettoyer(brutes)
    print(f"Lignes restantes après nettoyage : {len(mesures)}")

    print()
    print("=== Partie B : analyser ===")
    print("Débit par opérateur (Mbit/s) :")
    print(debit_par_operateur(mesures).to_string())
    print()
    print("Latence médiane par quartier (ms) :")
    print(latence_mediane_par_quartier(mesures).to_string())
    print()
    croise = tableau_croise(mesures)
    print("Débit moyen (Mbit/s), quartiers en lignes et opérateurs en colonnes :")
    print(croise.to_string())
    quartier, ecart = quartier_ecart_maximal(croise)
    print(f"Plus grand écart entre opérateurs : {quartier} ({ecart} Mbit/s).")
    print()
    print("Pourcentage de mesures dégradées (débit < 2 Mbit/s) :")
    print(taux_degrades(mesures).to_string())
    print()
    par_heure = debit_par_heure(mesures)
    print("Débit moyen selon l'heure (Mbit/s) :")
    print(par_heure.to_string())
    heures = ", ".join(f"{heure} h" for heure in heures_chargees(par_heure))
    print(
        f"Le réseau est le plus chargé à {heures} : le débit moyen y est le plus bas."
    )

    print()
    print("=== Partie C : représenter ===")
    tracer_debit_par_operateur(mesures, Path("debit_par_operateur.png"))
    tracer_debit_par_heure(mesures, Path("debit_par_heure.png"))
    print("Graphiques écrits : debit_par_operateur.png, debit_par_heure.png")


if __name__ == "__main__":
    main()
