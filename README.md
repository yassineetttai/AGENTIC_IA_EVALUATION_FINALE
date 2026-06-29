# Evaluation finale - Agentic RAG (Sante, nutrition et bien-etre)

Systeme RAG agentique construit avec LangGraph (sans `create_agent`), sur le
theme de la sante, de la nutrition et du bien-etre : alimentation equilibree,
activite physique, hydratation, gestion du poids et prevention des pathologies
liees a la nutrition.

## Stack

- LLM : Ollama local `llama3.2:3b`
- Embeddings : HuggingFace `sentence-transformers/all-MiniLM-L6-v2`
- Vectorstore : Chroma (persiste dans `data/chroma_db/`)
- Orchestration : LangGraph (`StateGraph`)

## Installation

```bash
uv sync --group dev
```

Assurez-vous qu'Ollama est lance et que le modele est disponible :

```bash
ollama pull llama3.2:3b
```

## Base documentaire

4 guides publics sur la sante, la nutrition et le bien-etre (OMS, Sante
Publique France, PNNS / Manger Bouger) :

```bash
uv run python download_pdfs.py   # telecharge les PDF dans data/pdfs/
uv run python ingest.py          # construit le vectorstore Chroma
```

> **Note** : si les URLs de telechargement sont inaccessibles, placez
> manuellement vos propres PDF dans `data/pdfs/` avant de lancer `ingest.py`.

## Utilisation

```bash
uv run python main.py
```

Chat interactif avec memoire conversationnelle (un `thread_id` par session).

## Architecture du graphe

```bash
uv run python generate_graph.py
```

Genere `graph.mmd` (et `graph.png` si internet disponible). Le graphe suit le
pattern Agentic RAG retrieve -> grade -> generate/rewrite :

- `agent` : le LLM decide d'appeler `retrieve_documents`,
  `calculate_bmi`, `calculate_daily_calories`, `calculate_water_intake`,
  ou de repondre.
- `tools` : execute les outils demandes.
- `grade_documents` : evalue la pertinence des documents recuperes.
- `rewrite_query` : reformule la question si les documents ne sont pas
  pertinents (jusqu'a 2 fois), puis retourne a `agent`.

La memoire conversationnelle est assuree par un `InMemorySaver` (checkpointer)
indexe par `thread_id`.

## Outils

- `retrieve_documents(query)` : recherche semantique dans la base documentaire
  sante/nutrition.
- `calculate_bmi(poids_kg, taille_m)` : calcul de l'Indice de Masse Corporelle
  (IMC) avec classification OMS.
- `calculate_daily_calories(sexe, poids_kg, taille_cm, age, niveau_activite)` :
  estimation du besoin calorique quotidien via la formule de Harris-Benedict
  revisee.
- `calculate_water_intake(poids_kg, activite_physique)` : estimation de la
  quantite d'eau recommandee par jour.

## Tests

```bash
uv run pytest -v
```

## Evaluation

```bash
uv run python -m evaluation.run_evaluation
```

Execute 10 questions simples + 10 questions complexes, mesure le temps de
reponse et enregistre les sources recuperees dans
`evaluation/results/results.csv`.
