"""Telecharge 4 PDF de la base documentaire (sante, nutrition et
bien-etre) dans data/pdfs/.

Lancer avec : uv run python download_pdfs.py
"""
import urllib.request
from pathlib import Path

PDF_DIR = Path(__file__).resolve().parent / "data" / "pdfs"

SOURCES = {
    "oms_guide_alimentation_saine.pdf": (
        "https://iris.who.int/bitstream/handle/10665/349087/WHO-EURO-2021-2628-42390-58587-fre.pdf"
    ),
    "guide_nutrition_sport_sante.pdf": (
        "https://www.santepubliquefrance.fr/content/download/120697/1426107"
    ),
    "bien_manger_bouger_pnns.pdf": (
        "https://www.mangerbouger.fr/content/download/69155/1306031/file/Guide-nutrition-pour-tous.pdf"
    ),
    "guide_activite_physique_oms.pdf": (
        "https://iris.who.int/bitstream/handle/10665/341228/9789240029149-fre.pdf"
    ),
}


def download_all() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for filename, url in SOURCES.items():
        dest = PDF_DIR / filename
        if dest.exists():
            print(f"OK (deja present) : {filename}")
            continue
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                dest.write_bytes(response.read())
            size_kb = dest.stat().st_size / 1024
            print(f"Telecharge : {filename} ({size_kb:.0f} KB)")
        except Exception as exc:
            print(f"ECHEC : {filename} ({exc}). Verifiez l'URL ou ajoutez le PDF manuellement.")


if __name__ == "__main__":
    download_all()
