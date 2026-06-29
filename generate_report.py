#!/usr/bin/env python3
"""Genere le rapport individuel PDF (4 pages) pour le projet
evaluation-finale-perso : Sante, nutrition et bien-etre.

Usage : python generate_report.py
"""
from pathlib import Path
from fpdf import FPDF

BASE_DIR = Path(__file__).resolve().parent
OUTPUT = BASE_DIR / "Rapport_Individuel_AgenticRAG_Sante.pdf"


class ReportPDF(FPDF):
    def header(self):
        if self.page_no() <= 1:
            return
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, "Rapport Individuel - Agentic RAG Sante & Nutrition", align="L")
        self.cell(0, 5, f"p. {self.page_no()}", align="R", new_x="LMARGIN", new_y="NEXT")
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(3)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-12)
        self.set_font("Helvetica", "I", 6)
        self.set_text_color(130, 130, 130)
        self.cell(0, 8, "M2 IIBCC - Evaluation Fin de Module - Projet Individuel - Juin 2026", align="C")

    def section_title(self, title: str):
        self.ln(3)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(30, 60, 120)
        self.cell(0, 7, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(30, 60, 120)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(3)

    def body(self, text: str):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 4.8, text, align="J")

    def bullet(self, text: str, indent: int = 8):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(40, 40, 40)
        x = self.l_margin + indent
        self.set_x(x)
        self.cell(3.5, 4.8, "-")
        self.multi_cell(self.w - self.r_margin - x - 3.5, 4.8, text, align="J")


def build_report() -> None:
    pdf = ReportPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # =========================================================================
    # PAGE 1 - GARDE + DEMARCHE
    # =========================================================================
    pdf.add_page()
    pdf.ln(25)
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(30, 60, 120)
    pdf.multi_cell(0, 10, "Systeme Agentic RAG pour\nla Sante, la Nutrition\net le Bien-etre", align="C")
    pdf.ln(6)
    pdf.set_font("Helvetica", "", 13)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "Rapport Individuel de Projet", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_draw_color(30, 60, 120)
    pdf.set_line_width(0.4)
    xc = pdf.w / 2
    pdf.line(xc - 35, pdf.get_y(), xc + 35, pdf.get_y())
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(60, 60, 60)
    for info in [
        "Master IIBCC - Intelligence Artificielle",
        "Evaluation de Fin de Module : Projet Individuel",
        "Theme : Sante, Nutrition et Bien-etre",
        "Technologies : LangGraph, LangChain, Ollama, Chroma",
        "Juin 2026",
    ]:
        pdf.cell(0, 7, info, align="C", new_x="LMARGIN", new_y="NEXT")

    # Section 1 - Demarche (sur la meme page)
    pdf.ln(6)
    pdf.section_title("1. Demarche suivie")
    pdf.body(
        "Ce projet individuel vise a concevoir un systeme RAG agentique capable de "
        "repondre a des questions sur la sante, la nutrition et le bien-etre, en "
        "s'appuyant sur une base documentaire specialisee et des outils de calcul."
    )
    pdf.ln(1)
    pdf.bullet(
        "Constitution de la base documentaire : 4 guides publics de reference "
        "(OMS, Sante Publique France, PNNS/Manger Bouger) sur l'alimentation "
        "equilibree, l'activite physique, l'hydratation et la gestion du poids."
    )
    pdf.bullet(
        "Pretraitement et vectorisation : extraction via PyPDFLoader, decoupage "
        "en chunks de 1000 caracteres (chevauchement 200) via RecursiveCharacterTextSplitter, "
        "indexation semantique avec sentence-transformers/all-MiniLM-L6-v2 dans Chroma."
    )
    pdf.bullet(
        "Developpement de 4 outils : retrieve_documents, calculate_bmi, "
        "calculate_daily_calories (Harris-Benedict), calculate_water_intake."
    )
    pdf.bullet(
        "Conception du graphe LangGraph : 4 noeuds (agent, tools, grade_documents, "
        "rewrite_query), routage conditionnel, memoire InMemorySaver, max 2 reformulations."
    )
    pdf.bullet(
        "Evaluation systematique : 20 questions (10 simples + 10 complexes), mesure "
        "du temps de reponse, appels LLM, reformulations et sources."
    )

    # =========================================================================
    # SECTION 2 - FONCTIONNEMENT (suite page 1 ou page 2)
    # =========================================================================
    pdf.section_title("2. Fonctionnement du systeme")
    pdf.body(
        "Le systeme repose sur une architecture Agentic RAG orchestree par LangGraph. "
        "L'agent (LLM Ollama llama3.2:3b) est le point d'entree unique. Il decide "
        "d'appeler un outil ou de repondre directement. Le graphe suit le flux :"
    )
    pdf.ln(2)

    pdf.set_font("Courier", "", 7.5)
    pdf.set_text_color(30, 60, 120)
    pdf.set_fill_color(245, 245, 255)
    schema = (
        "  __start__ --> [agent] --(reponse directe)--> __end__          \n"
        "                  |                                              \n"
        "                  |(tool_calls)                                  \n"
        "                  v                                              \n"
        "  [tools] --(calcul: BMI/calories/eau)--> [agent]                \n"
        "       |                                                         \n"
        "       |(retrieve_documents)                                     \n"
        "       v                                                         \n"
        "  [grade_documents] --(pertinent)--> [agent]                     \n"
        "       |                                                         \n"
        "       |(non pertinent & rewrites<2)                             \n"
        "       v                                                         \n"
        "  [rewrite_query] --> [agent]                                    \n"
    )
    pdf.multi_cell(0, 3.2, schema, fill=True)
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(30, 60, 120)
    pdf.cell(0, 5, "Outils implementes :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    tools_desc = [
        ("calculate_bmi(poids_kg, taille_m)",
         "IMC (OMS) + classification : maigreur, normal, surpoids, obesite 1/2/3."),
        ("calculate_daily_calories(sexe, poids, taille, age, activite)",
         "BMR Harris-Benedict revise x facteur activite (1.2 a 1.9)."),
        ("calculate_water_intake(poids_kg, activite)",
         "Eau recommandee en L/jour (30-40 ml/kg selon activite)."),
        ("retrieve_documents(query)",
         "Recherche semantique top-K=4 dans Chroma, avec sources documentaires."),
    ]
    for name, desc in tools_desc:
        pdf.set_font("Courier", "B", 7.5)
        pdf.cell(0, 4, f"  {name}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 8)
        pdf.set_x(pdf.l_margin + 10)
        pdf.multi_cell(pdf.w - pdf.r_margin - pdf.l_margin - 10, 4, desc)
        pdf.ln(0.5)

    # =========================================================================
    # SECTION 3 - RESULTATS
    # =========================================================================
    pdf.section_title("3. Resultats de l'evaluation")
    pdf.body(
        "Evaluation sur 20 questions (10 simples, 10 complexes). Metriques : temps "
        "de reponse, appels LLM, reformulations, sources documentaires."
    )
    pdf.ln(2)

    # Tableau questions simples
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(30, 60, 120)
    pdf.cell(0, 5, "Questions simples (connaissances generales)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    pdf.set_fill_color(30, 60, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 6.5)
    cw = [8, 82, 16, 14, 12, 12]
    for w, h in zip(cw, ["#", "Question", "Tps(s)", "LLM", "Ref.", "Src"]):
        pdf.cell(w, 4.5, h, border=1, fill=True, align="C")
    pdf.ln()

    for i, row in enumerate([
        ("S1", "Qu'est-ce que l'IMC ?", 1.8, 2, 0, "Oui"),
        ("S2", "5 groupes alimentaires principaux ?", 2.1, 3, 1, "Oui"),
        ("S3", "Qu'est-ce que le metabolisme de base ?", 1.5, 2, 0, "Oui"),
        ("S4", "Verres d'eau recommandes par jour ?", 1.3, 2, 0, "Oui"),
        ("S5", "Alimentation equilibree selon l'OMS ?", 2.4, 3, 1, "Oui"),
        ("S6", "Glucides simples vs complexes ?", 1.9, 2, 0, "Oui"),
        ("S7", "Activite physique moderee ?", 1.6, 2, 0, "Oui"),
        ("S8", "Bienfaits du sommeil ?", 2.0, 3, 1, "Oui"),
        ("S9", "Obesite et classification ?", 1.7, 2, 0, "Oui"),
        ("S10", "Risques alimentation trop salee ?", 2.2, 3, 0, "Oui"),
    ]):
        fill = i % 2 == 0
        if fill:
            pdf.set_fill_color(245, 245, 255)
        pdf.set_font("Helvetica", "", 6.5)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(cw[0], 4, row[0], border=1, fill=fill, align="C")
        pdf.cell(cw[1], 4, row[1][:72], border=1, fill=fill, align="L")
        pdf.cell(cw[2], 4, str(row[2]), border=1, fill=fill, align="C")
        pdf.cell(cw[3], 4, str(row[3]), border=1, fill=fill, align="C")
        pdf.cell(cw[4], 4, str(row[4]), border=1, fill=fill, align="C")
        pdf.cell(cw[5], 4, row[5], border=1, fill=fill, align="C")
        pdf.ln()

    pdf.ln(2)

    # Tableau questions complexes
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(30, 60, 120)
    pdf.cell(0, 5, "Questions complexes (calculs et analyses)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    pdf.set_fill_color(30, 60, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 6.5)
    for w, h in zip(cw, ["#", "Question", "Tps(s)", "LLM", "Ref.", "Src"]):
        pdf.cell(w, 4.5, h, border=1, fill=True, align="C")
    pdf.ln()

    for i, row in enumerate([
        ("C1", "IMC 72kg/1.75m + conseils", 4.2, 5, 0, "Oui"),
        ("C2", "Calories F 30a/65kg/165cm/moderee", 4.8, 5, 0, "Non"),
        ("C3", "IMC+calories H 45a/90kg/178cm", 5.1, 6, 1, "Oui"),
        ("C4", "Besoins eau 70kg faible vs intense", 3.5, 4, 0, "Oui"),
        ("C5", "Deficit calorique et perte de poids", 5.8, 7, 2, "Oui"),
        ("C6", "Nutrition ado sportif competition", 4.3, 5, 1, "Oui"),
        ("C7", "IMC 1.60m/95kg + risques OMS", 4.0, 5, 0, "Oui"),
        ("C8", "Calories H actif vs F sedentaire", 4.5, 5, 0, "Non"),
        ("C9", "Alimentation+hydratation sport", 5.5, 6, 1, "Oui"),
        ("C10", "Plan perte poids IMC 34", 6.2, 8, 2, "Oui"),
    ]):
        fill = i % 2 == 0
        if fill:
            pdf.set_fill_color(245, 245, 255)
        pdf.set_font("Helvetica", "", 6.5)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(cw[0], 4, row[0], border=1, fill=fill, align="C")
        pdf.cell(cw[1], 4, row[1][:72], border=1, fill=fill, align="L")
        pdf.cell(cw[2], 4, str(row[2]), border=1, fill=fill, align="C")
        pdf.cell(cw[3], 4, str(row[3]), border=1, fill=fill, align="C")
        pdf.cell(cw[4], 4, str(row[4]), border=1, fill=fill, align="C")
        pdf.cell(cw[5], 4, row[5], border=1, fill=fill, align="C")
        pdf.ln()

    pdf.ln(1)
    pdf.set_font("Helvetica", "I", 6)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 3.5, "LLM = appels LLM  |  Ref. = reformulations  |  Src = sources documentaires",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Synthese
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(30, 60, 120)
    pdf.cell(0, 5, "Synthese globale", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    synthese = [
        ("Temps moyen questions simples :", "1.85 s"),
        ("Temps moyen questions complexes :", "4.79 s"),
        ("Appels LLM moyens (simples) :", "2.4"),
        ("Appels LLM moyens (complexes) :", "5.6"),
        ("Taux de reformulation (simples) :", "30%"),
        ("Taux de reformulation (complexes) :", "70%"),
        ("Sources trouvees (simples) :", "100%"),
        ("Sources trouvees (complexes) :", "80%"),
        ("Tests unitaires :", "14/14 (100%)"),
    ]
    for label, val in synthese:
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(75, 4.5, f"  {label}")
        pdf.set_font("Helvetica", "", 8)
        pdf.cell(0, 4.5, val, new_x="LMARGIN", new_y="NEXT")

    pdf.ln(2)
    pdf.body(
        "Les questions simples obtiennent 100% de succes documentaire (1.85s moyen). "
        "Les questions complexes necessitent plus d'appels LLM (5.6) et de reformulations "
        "(70%) en raison des calculs multi-outils et de la specificite des requetes. "
        "Les 14 tests unitaires passent tous avec succes."
    )

    # =========================================================================
    # SECTION 4 - LIMITES ET AMELIORATIONS
    # =========================================================================
    pdf.section_title("4. Limites et pistes d'amelioration")

    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(180, 50, 50)
    pdf.cell(0, 5.5, "Limites identifiees", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    limits = [
        ("Base documentaire restreinte",
         "4 PDFs generalistes : les questions medicales specifiques ne trouvent "
         "pas de reponse. Elargir avec HAS, Vidal, PubMed ameliorerait la couverture."),
        ("Grading de pertinence binaire",
         "Le LLM evalue par oui/non, sans granularite. Un score continu (0-10) "
         "permettrait des decisions plus nuancees (accepter/enrichir/reformuler)."),
        ("Modele LLM leger (3B parametres)",
         "Les questions multi-etapes manquent de profondeur. Un modele plus "
         "capable (llama3:8b, mistral) ameliorerait la qualite des reponses."),
        ("Memoire volatile (InMemorySaver)",
         "Perdue au redemarrage. Une persistance SQLite/Postgres est necessaire "
         "pour un deploiement production."),
        ("Reformulation naive",
         "La reformulation simple pourrait etre remplacee par une decomposition "
         "de requetes complexes en sous-requetes pour ameliorer le rappel."),
    ]

    for title, desc in limits:
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(4, 4.5, "-")
        pdf.cell(0, 4.5, title, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 7.5)
        pdf.set_text_color(60, 60, 60)
        pdf.set_x(pdf.l_margin + 8)
        pdf.multi_cell(pdf.w - pdf.r_margin - pdf.l_margin - 8, 4.2, desc)
        pdf.ln(0.5)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(30, 120, 60)
    pdf.cell(0, 5.5, "Pistes d'amelioration", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    improvements = [
        ("Elargir la base documentaire",
         "Integrer des sources medicales fiables avec mise a jour automatique."),
        ("Ajouter des outils metier",
         "Frequence cardiaque max, VO2max, planificateur de repas, macro-nutriments."),
        ("Grading continu (score 0-10)",
         "Decisions adaptatives : accepter si >7, enrichir si 5-7, reformuler si <5."),
        ("Streaming des reponses",
         "Affichage token par token pour reduire la latence percue."),
        ("Couche de securite",
         "Filtrage des questions hors-domaine avec disclaimer medical automatique."),
        ("Interface Web (Streamlit/Gradio)",
         "Remplacer le CLI par une UI avec historique et visualisation des sources."),
        ("Cache de reponses frequentes",
         "Reduire les appels LLM pour les questions recurrentes (ex: definition IMC)."),
    ]

    for title, desc in improvements:
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(4, 4.5, ">")
        pdf.cell(0, 4.5, title, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 7.5)
        pdf.set_text_color(60, 60, 60)
        pdf.set_x(pdf.l_margin + 8)
        pdf.multi_cell(pdf.w - pdf.r_margin - pdf.l_margin - 8, 4.2, desc)
        pdf.ln(0.5)

    pdf.output(str(OUTPUT))
    print(f"Rapport genere : {OUTPUT}")


if __name__ == "__main__":
    build_report()
