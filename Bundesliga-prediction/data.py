import requests
from functions import *


Test = np.array([[3, 8, 0, 3, 8, 0], [3, 8, 0, 3, 8, 0], [3, 8, 0, 3, 8, 0]])
FCB = np.array([[3, 2, 1, 3, 2, 1], [3, 5, 2, 0, 2, 3], [3, 2, 1, 3, 1, 0]])
RBL = np.array([[1.5, 0, 0, 3, 1, 0], [0, 1, 3, 3, 1, 0], [3, 1, 0, 1.5, 2, 2]])
B04 = np.array([[0, 1, 2, 3, 4, 0], [1.5, 1, 1, 0, 1, 2], [3, 2, 1, 0, 0, 1]])
BVB = np.array([[0, 1, 5, 0, 1, 2], [3, 2, 0, 3, 3, 1], [1.5, 1, 1, 0, 1, 2]])
WOB = np.array([[3, 2, 1, 0, 0, 2], [3, 1, 0, 1.5, 2, 2], [1.5, 2, 2, 3, 2, 0]])
Union = np.array([[3, 2, 1, 1.5, 2, 2], [1.5, 2, 2, 3, 2, 0], [3, 1, 0, 0, 0, 1]])
BMG = np.array([[0, 1, 2, 1.5, 3, 3], [3, 3, 2, 3, 1, 0], [3, 1, 0, 1.5, 2, 2]])
SGE = np.array([[1.5, 3, 3, 3, 2, 0], [3, 2, 1, 3, 2, 0], [3, 3, 1, 1.5, 2, 2]])
SCF = np.array([[3, 4, 1, 3, 2, 0], [3, 5, 0, 3, 3, 1], [0, 1, 2, 1.5, 2, 2]])
VfB = np.array([[1.5, 2, 2, 0, 0, 1], [0, 0, 1, 3, 4, 1], [1.5, 2, 2, 0, 0, 3]])
TSG = np.array([[0, 0, 1, 3, 2, 1], [0, 1, 3, 0, 0, 4], [1.5, 0, 0, 3, 3, 0]])
FCA = np.array([[0, 0, 2, 3, 1, 0], [0, 1, 4, 3, 1, 0], [0, 0, 2, 0, 0, 1]])
HSV = np.array([[0, 1, 2, 3, 1, 0], [0, 0, 2, 1.5, 1, 1], [3, 2, 0, 0, 0, 1]])
FC = np.array([[1.5, 0, 0, 0, 1, 4], [3, 3, 0, 0, 0, 1], [0, 0, 3, 1.5, 0, 0]])
HDH = np.array([[0, 0, 1, 0, 0, 2], [3, 1, 0, 3, 1, 0], [3, 3, 0, 1.5, 0, 0]])
STP = np.array([[0, 0, 4, 1.5, 0, 0], [0, 0, 1, 0, 0, 5], [1.5, 0, 0, 3, 2, 1]])
M05 = np.array([[0, 0, 1, 1.5, 0, 0], [0, 0, 2, 0, 2, 5], [0, 0, 2, 1.5, 1, 1]])
SVW = np.array([[0, 0, 1, 1.5, 2, 2], [3, 4, 0, 0, 0, 3], [0, 1, 2, 0, 1, 3]])
Bundesliga = [FCB, RBL, B04, BVB, WOB, Union, BMG, SGE, SCF, VfB, TSG, FCA, HSV, FC, HDH, STP, M05, SVW, "FCB", "RBL", "B04", "BVB", "WOB", "Union", "BMG", "SGE", "SCF", "VfB", "TSG", "FCA", "HSV", "FC", "HDH", "STP", "M05", "SVW"]



# Mapping: OpenLigaDB-Kurznamen → deine Variablen
TEAM_MAP = {
    "FC Bayern München": FCB,
    "RB Leipzig": RBL,
    "Bayer 04 Leverkusen": B04,
    "Borussia Dortmund": BVB,
    "VfL Wolfsburg": WOB,
    "1. FC Union Berlin": Union,
    "Borussia Mönchengladbach": BMG,
    "Eintracht Frankfurt": SGE,
    "SC Freiburg": SCF,
    "VfB Stuttgart": VfB,
    "TSG Hoffenheim": TSG,
    "FC Augsburg": FCA,
    "Hamburger SV": HSV,
    "1. FC Köln": FC,
    "1. FC Heidenheim 1846": HDH,
    "FC St. Pauli": STP,
    "1. FSV Mainz 05": M05,
    "SV Werder Bremen": SVW,
}



def load_spieltag(spieltag: int, saison: str = "2025"):
    url = f"https://api.openligadb.de/getmatchdata/bl1/{saison}/{spieltag}"
    matches = requests.get(url).json()

    for match in matches:
        # Nur abgeschlossene Spiele verarbeiten
        if not match["matchIsFinished"]:
            continue

        home_name = match["team1"]["teamName"]
        away_name = match["team2"]["teamName"]

        # Letztes Ergebnis nehmen (Endergebnis, nicht Halbzeit)
        results = match["matchResults"]
        if not results:
            continue
        final = max(results, key=lambda r: r["resultOrderID"])
        hg = final["pointsTeam1"]
        ag = final["pointsTeam2"]

        home = TEAM_MAP.get(home_name)
        away = TEAM_MAP.get(away_name)

        if home is None or away is None:
            print(f"⚠️  Unbekanntes Team: {home_name} oder {away_name}")
            continue

        result(home, away, hg, ag)
        print(f"✅ {home_name} {hg}:{ag} {away_name}")

def load_saison(von: int = 1, bis: int = 34, saison: str = "2025"):
    for spieltag in range(von, bis + 1):
        print(f"\n── Spieltag {spieltag} ──")
        load_spieltag(spieltag, saison)

def predict_spieltag(spieltag: int = 1, saison: str = "2025"):
    url = f"https://api.openligadb.de/getmatchdata/bl1/{saison}/{spieltag}"
    matches = requests.get(url).json()
    print(f"\n── Vorhersage für den {spieltag}. Spieltag ──")
    for match in matches:
        home_name = match["team1"]["teamName"]
        away_name = match["team2"]["teamName"]

        home = TEAM_MAP.get(home_name)
        away = TEAM_MAP.get(away_name)
        prediction = predict(home, away)

        print(f"{home_name} vs {away_name} {prediction[0]}:{prediction[1]}")

