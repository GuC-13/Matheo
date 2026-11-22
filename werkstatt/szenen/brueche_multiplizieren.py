from matheo_stil import *

META = {
    "id": "brueche-multiplizieren",
    "titel": "Brüche multiplizieren – ein Anteil vom Anteil",
    "lernziele": ["M2K1-1b-4"],
    "uebungen": ["m2-1b-mul"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "2/3 · 4/5 heisst 2/3 von 4/5. Im Quadrat entstehen 3 · 5 Felder, 2 · 4 davon sind doppelt gefärbt: "
                "Zähler mal Zähler, Nenner mal Nenner.",
    "merksatz": "Brüche multiplizieren: Zähler mal Zähler, Nenner mal Nenner. Vorher kürzen, wenn möglich.",
}

Q = 3.9
X0, Y0 = -6.0, -2.0


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Brüche multiplizieren")
        X = 3.3

        # 1 — 4/5
        rahmen = kasten(X0, Y0, Q, Q, randbreite=4)
        streifen = VGroup(*[kasten(X0 + i * Q / 5, Y0, Q / 5, Q, BLAU, 0.45, randbreite=2) for i in range(4)])
        leer = kasten(X0 + 4 * Q / 5, Y0, Q / 5, Q, randbreite=2)
        l45 = formel(r"\frac{4}{5}", 40, color=BLAU).move_to(V(X0 + 0.4 * Q, Y0 + Q + 0.5))
        auf = formel(r"\frac{2}{3} \cdot \frac{4}{5} = \ ?", 52).move_to(V(X, 2.15))
        self.schritt("2/3 · 4/5 bedeutet: 2/3 von 4/5. Zuerst 4/5 des Quadrats: 5 Streifen, 4 gefärbt.")
        self.play(Create(rahmen), Write(auf))
        self.play(FadeIn(streifen, lag_ratio=0.2), FadeIn(leer), Write(l45))
        self.pause(3)

        # 2 — davon 2/3
        quer = VGroup(*[Line(V(X0, Y0 + k * Q / 3), V(X0 + Q, Y0 + k * Q / 3), stroke_width=2) for k in (1, 2)])
        doppelt = VGroup(*[kasten(X0 + i * Q / 5, Y0 + j * Q / 3, Q / 5, Q / 3, ROT, 0.6, randbreite=2) for j in range(2) for i in range(4)])
        l23 = formel(r"\frac{2}{3}", 40, color=ROT).move_to(V(X0 + Q + 0.5, Y0 + Q / 3))
        self.schritt("Davon 2/3: quer in 3 Teile teilen und 2 davon nehmen. Das rote Stück ist das Ergebnis.")
        self.play(Create(quer))
        self.play(FadeIn(doppelt, lag_ratio=0.1), Write(l23))
        self.pause(3)

        # 3 — zählen
        z1 = formel(r"3 \cdot 5 = 15\ \text{Felder}", 40).move_to(V(X, 0.85))
        z2 = formel(r"2 \cdot 4 = 8\ \text{davon rot}", 40, color=ROT).move_to(V(X, 0.2))
        self.schritt("Das Quadrat hat 3 · 5 = 15 gleiche Felder. Rot sind 2 · 4 = 8 davon.")
        self.play(Write(z1))
        self.play(Write(z2), Indicate(doppelt, color=ROT, scale_factor=1.03))
        self.pause(3)

        # 4 — Regel
        erg = formel(r"\frac{2}{3} \cdot \frac{4}{5} = \frac{2 \cdot 4}{3 \cdot 5} = \frac{8}{15}", 48).move_to(V(X, 2.15))
        self.schritt("Also 8/15. Zähler mal Zähler, Nenner mal Nenner.")
        self.play(ReplacementTransform(auf, erg))
        self.pause(3)

        # 5 — vorher kürzen
        tipp = formel(r"\frac{3}{4} \cdot \frac{2}{9} = \frac{3 \cdot 2}{4 \cdot 9} = \frac{1 \cdot 1}{2 \cdot 3} = \frac{1}{6}", 38).move_to(V(X, -2.35))
        self.schritt("Tipp: vor dem Ausrechnen kürzen. Hier 3 mit 9 und 2 mit 4 – es bleibt 1/6.")
        self.play(Write(tipp))
        self.pause(3.5)

        # 6 — Merksatz
        merk = formel(r"\frac{a}{b} \cdot \frac{c}{d} = \frac{a \cdot c}{b \cdot d}", 50).move_to(V(X, -0.45))
        self.schritt("Für alle Brüche gilt: Zähler mal Zähler, Nenner mal Nenner.")
        self.play(FadeOut(z1, z2), FadeIn(merk))
        self.merksatz(merk)
        self.pause(3.5)
