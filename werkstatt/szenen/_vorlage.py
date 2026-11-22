"""Vorlage für einen neuen Matheo-Clip. Kopieren, umbenennen, META ausfüllen.
Bauen:  python3 werkstatt/bauen.py werkstatt/szenen/<datei>.py --entwurf
"""
from matheo_stil import *

META = {
    "id": "thema-kernidee",                 # klein, mit Bindestrich; wird Dateiname des Clips
    "titel": "Titel, wie er in der App steht",
    "lernziele": ["M1K7-7c-4"],             # IDs aus daten/katalog.json (ein Clip darf mehrere abdecken)
    "uebungen": ["7c-flaeche"],             # Mathe-Duell-Übungen (IDs aus mathe-duell-app/index.html), für «Selbst üben»
    "kernidee": "Ein bis zwei Sätze: Welche Einsicht soll nach dem Clip da sein?",
    "merksatz": "Der Satz/die Formel fürs Heft.",
    # "poster_t": 12.0,                     # optional: Sekunde für das Vorschaubild (Standard: Schlussbild)
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Kurzer Titel")

        self.schritt("Erster Satz: Was sehen wir?")
        # … Objekte aufbauen …
        self.pause(2.5)

        self.schritt("Zweiter Satz: Was verändert sich?")
        # … die eine entscheidende Bewegung …
        self.pause(2.5)

        satz = formel("A = g \\cdot h").move_to([3.4, 0, 0])
        self.schritt("Schlusssatz in Worten.")
        self.play(Write(satz))
        self.merksatz(satz)
        self.pause(3.5)
