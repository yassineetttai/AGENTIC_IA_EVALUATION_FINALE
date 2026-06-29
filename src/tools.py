from pathlib import Path

from langchain.tools import tool

from src.config import RETRIEVAL_K
from src.vectorstore import get_vectorstore


@tool
def calculate_bmi(poids_kg: float, taille_m: float) -> dict:
    """Calcule l'Indice de Masse Corporelle (IMC) selon la formule
    standard de l'OMS (poids / taille^2) et retourne la classification
    associee.

    Args:
        poids_kg: poids de la personne en kilogrammes (kg).
        taille_m: taille de la personne en metres (m).
    """
    if taille_m <= 0:
        return {"error": "La taille doit etre superieure a 0."}
    bmi = poids_kg / (taille_m ** 2)
    if bmi < 18.5:
        categorie = "Insuffisance ponderale (maigreur)"
    elif 18.5 <= bmi < 25:
        categorie = "Poids normal (corpulence normale)"
    elif 25 <= bmi < 30:
        categorie = "Surpoids"
    elif 30 <= bmi < 35:
        categorie = "Obesite moderee (classe 1)"
    elif 35 <= bmi < 40:
        categorie = "Obesite severe (classe 2)"
    else:
        categorie = "Obesite morbide (classe 3)"
    return {
        "bmi": round(bmi, 2),
        "categorie": categorie,
        "poids_kg": poids_kg,
        "taille_m": taille_m,
    }


@tool
def calculate_daily_calories(
    sexe: str,
    poids_kg: float,
    taille_cm: float,
    age: int,
    niveau_activite: str,
) -> dict:
    """Calcule le besoin calorique quotidien estime (Metabolisme de Base
    via la formule de Harris-Benedict revisee, puis multiplie par le
    facteur d'activite).

    Args:
        sexe: 'homme' ou 'femme'.
        poids_kg: poids en kilogrammes.
        taille_cm: taille en centimetres.
        age: age en annees.
        niveau_activite: 'sedentaire', 'leger', 'modere', 'actif' ou 'tres_actif'.
    """
    if sexe.lower() == "homme":
        bmr = 88.362 + (13.397 * poids_kg) + (4.799 * taille_cm) - (5.677 * age)
    else:
        bmr = 447.593 + (9.247 * poids_kg) + (3.098 * taille_cm) - (4.330 * age)

    facteurs = {
        "sedentaire": 1.2,
        "leger": 1.375,
        "modere": 1.55,
        "actif": 1.725,
        "tres_actif": 1.9,
    }
    facteur = facteurs.get(niveau_activite.lower(), 1.2)
    calories = bmr * facteur
    return {
        "bmr": round(bmr, 2),
        "calories_quotidiennes": round(calories, 2),
        "facteur_activite": facteur,
        "niveau_activite": niveau_activite,
    }


@tool
def calculate_water_intake(poids_kg: float, activite_physique: str) -> dict:
    """Calcule la quantite d'eau recommandee par jour en fonction du poids
    corporel et du niveau d'activite physique.

    Args:
        poids_kg: poids de la personne en kilogrammes.
        activite_physique: 'faible', 'moderee' ou 'intense'.
    """
    base_ml_per_kg = 30  # ml d'eau par kg de poids corporel (base OMS)
    if activite_physique.lower() == "moderee":
        base_ml_per_kg = 35
    elif activite_physique.lower() == "intense":
        base_ml_per_kg = 40

    eau_totale_ml = poids_kg * base_ml_per_kg
    eau_totale_l = eau_totale_ml / 1000
    verres = round(eau_totale_ml / 250)  # verres de 250ml

    return {
        "eau_recommandee_litres": round(eau_totale_l, 2),
        "eau_recommandee_ml": round(eau_totale_ml, 0),
        "verres_250ml": verres,
        "ml_par_kg": base_ml_per_kg,
        "niveau_activite": activite_physique,
    }


@tool
def retrieve_documents(query: str) -> str:
    """Recherche dans la base documentaire sur la sante, la nutrition et
    le bien-etre les passages les plus pertinents pour une question.

    Args:
        query: la question ou les mots-cles a rechercher.
    """
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(query, k=RETRIEVAL_K)
    if not docs:
        return "Aucun document pertinent trouve."
    formatted = []
    for doc in docs:
        source = Path(doc.metadata.get("source", "inconnu")).name
        page = doc.metadata.get("page", "?")
        formatted.append(f"[Source: {source}, page {page}]\n{doc.page_content}")
    return "\n\n---\n\n".join(formatted)


TOOLS = [retrieve_documents, calculate_bmi, calculate_daily_calories, calculate_water_intake]
TOOLS_BY_NAME = {t.name: t for t in TOOLS}
