import sys
sys.path.pop(0)  # evite que ce fichier pyxel.py masque la bibliotheque

from pathlib import Path
import pyxel

TUILE = 16
LARGEUR, HAUTEUR = 160, 144
HUD = 16
DELAI_VICTOIRE = 90  # 3 secondes a 30 images/s
FICHIER = Path(__file__).with_name("niveaux.txt")
DIRECTIONS = {
    pyxel.KEY_UP: (0, -1), pyxel.KEY_DOWN: (0, 1),
    pyxel.KEY_LEFT: (-1, 0), pyxel.KEY_RIGHT: (1, 0),
}


def lire_niveaux():
    blocs = FICHIER.read_text(encoding="utf-8").strip("\n").split("\n\n")
    return [bloc.splitlines() for bloc in blocs if bloc]


def charger(lignes):
    etat = {"murs": set(), "cibles": set(), "caisses": set(), "joueur": None,
            "coups": 0, "attente": 0,
            "largeur": max(map(len, lignes)), "hauteur": len(lignes)}
    for y, ligne in enumerate(lignes):
        for x, c in enumerate(ligne):
            if c == "#":
                etat["murs"].add((x, y))
            if c in ".*+":
                etat["cibles"].add((x, y))
            if c in "$*":
                etat["caisses"].add((x, y))
            if c in "@+":
                etat["joueur"] = (x, y)
    return etat


def deplacer(etat, dx, dy):
    x, y = etat["joueur"]
    case = (x + dx, y + dy)
    if case in etat["murs"]:
        return
    if case in etat["caisses"]:
        derriere = (case[0] + dx, case[1] + dy)
        if derriere in etat["murs"] or derriere in etat["caisses"]:
            return
        etat["caisses"].remove(case)
        etat["caisses"].add(derriere)
    etat["joueur"] = case
    etat["coups"] += 1
    if etat["cibles"] <= etat["caisses"]:
        etat["attente"] = DELAI_VICTOIRE


class Jeu:
    def __init__(self):
        self.niveaux = lire_niveaux()
        self.numero = 0
        self.fini = False
        self.etat = charger(self.niveaux[0])
        pyxel.init(LARGEUR, HAUTEUR, title="Pyxel Push")  # Echap quitte
        pyxel.run(self.update, self.draw)

    def update(self):
        if self.fini:
            return
        if self.etat["attente"]:
            self.etat["attente"] -= 1
            touches = [*DIRECTIONS, pyxel.KEY_SPACE, pyxel.KEY_RETURN]
            if any(pyxel.btnp(t) for t in touches) or not self.etat["attente"]:
                self.suivant()
        elif pyxel.btnp(pyxel.KEY_R):
            self.etat = charger(self.niveaux[self.numero])
        else:
            for touche, (dx, dy) in DIRECTIONS.items():
                if pyxel.btnp(touche, hold=8, repeat=5):
                    deplacer(self.etat, dx, dy)
                    break

    def suivant(self):
        if self.numero + 1 == len(self.niveaux):
            self.fini = True
        else:
            self.numero += 1
            self.etat = charger(self.niveaux[self.numero])

    def draw(self):
        pyxel.cls(0)
        if self.fini:
            pyxel.text(52, 60, "BRAVO !", 10)
            pyxel.text(20, 76, "Tous les niveaux sont finis", 7)
            pyxel.text(44, 100, "Echap : quitter", 13)
            return
        e = self.etat
        ox = (LARGEUR - e["largeur"] * TUILE) // 2
        oy = HUD + (HAUTEUR - 2 * HUD - e["hauteur"] * TUILE) // 2
        pos = lambda case: (ox + case[0] * TUILE, oy + case[1] * TUILE)
        for case in e["murs"]:
            x, y = pos(case)
            pyxel.rect(x, y, TUILE, TUILE, 4)
            pyxel.rectb(x, y, TUILE, TUILE, 2)
            pyxel.line(x, y + 8, x + 15, y + 8, 2)
        for case in e["cibles"]:
            x, y = pos(case)
            pyxel.circb(x + 8, y + 8, 4, 8)
        for case in e["caisses"]:
            x, y = pos(case)
            couleur = 11 if case in e["cibles"] else 9
            pyxel.rect(x + 1, y + 1, 14, 14, couleur)
            pyxel.rectb(x + 1, y + 1, 14, 14, 7)
            pyxel.line(x + 3, y + 3, x + 12, y + 12, 4)
            pyxel.line(x + 12, y + 3, x + 3, y + 12, 4)
        x, y = pos(e["joueur"])
        pyxel.circ(x + 8, y + 4, 3, 15)
        pyxel.rect(x + 4, y + 8, 9, 7, 12)
        pyxel.text(4, 5, f"Niveau {self.numero + 1}/{len(self.niveaux)}", 7)
        pyxel.text(104, 5, f"Coups: {e['coups']}", 7)
        pyxel.text(4, HAUTEUR - 10, "Fleches  R:recommencer  Echap", 13)
        if e["attente"]:
            pyxel.rect(30, 62, 100, 20, 1)
            pyxel.text(52, 69, "NIVEAU REUSSI !", 10)


Jeu()