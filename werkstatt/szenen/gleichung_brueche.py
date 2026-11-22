from matheo_stil import *

META = {
    "id": "gleichung-mit-bruechen",
    "titel": "Gleichungen mit Brüchen – die Nenner loswerden",
    "lernziele": ["M2K1-1c-1"],
    "uebungen": ["m2-1c-fraceq"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Multipliziert man beide Seiten mit einem gemeinsamen Nenner, verschwinden alle Brüche. "
                "Übrig bleibt eine gewöhnliche Gleichung.",
    "merksatz": "Gleichung mit Brüchen: beide Seiten mit dem gemeinsamen Nenner multiplizieren – jeden Summanden!",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Gleichungen mit Brüchen")
        XM, XO = -1.2, 4.3
        ys = [2.25, 0.95, -0.15, -1.0, -1.85]

        def zeile(teile, y, farben=None, groesse=48):
            m = MathTex(*teile, font_size=groesse)
            for i, f in (farben or {}).items():
                m[i].set_color(f)
            gleich = teile.index("=")
            return m.shift(V(XM, y) - m[gleich].get_center())

        op = lambda tex, y: formel(tex, 42, color=ROT).move_to(V(XO, y))

        # 1 — Gleichung
        g1 = zeile([r"\frac{x}{2}", "+", r"\frac{x}{3}", "=", "5"], ys[0], {0: BLAU, 2: GRUEN})
        self.schritt("Eine Gleichung mit Brüchen: x/2 + x/3 = 5. Die Nenner 2 und 3 stören.")
        self.play(Write(g1))
        self.pause(2.5)

        # 2 — mal 6
        o1 = op(r"|\ \cdot 6", ys[0])
        self.schritt("Idee: beide Seiten mit einem gemeinsamen Nenner multiplizieren. Hier mit 6.")
        self.play(Write(o1))
        self.pause(2.5)

        # 3 — jeden Summanden
        g2 = zeile([r"\frac{6 \cdot x}{2}", "+", r"\frac{6 \cdot x}{3}", "=", r"6 \cdot 5"], ys[1], {0: BLAU, 2: GRUEN})
        self.schritt("Wichtig: Jeder Summand wird mal 6 gerechnet – links beide Brüche, rechts die 5.")
        self.play(TransformFromCopy(g1[0], g2[0]), FadeIn(g2[1]))
        self.play(TransformFromCopy(g1[2], g2[2]), FadeIn(g2[3]))
        self.play(TransformFromCopy(g1[4], g2[4]))
        self.pause(2.5)

        # 4 — kürzen
        g3 = zeile(["3x", "+", "2x", "=", "30"], ys[2], {0: BLAU, 2: GRUEN})
        self.schritt("Kürzen: 6 : 2 = 3 und 6 : 3 = 2. Die Brüche sind weg: 3x + 2x = 30.")
        self.play(TransformFromCopy(g2[0], g3[0]), FadeIn(g3[1]))
        self.play(TransformFromCopy(g2[2], g3[2]), FadeIn(g3[3]), TransformFromCopy(g2[4], g3[4]))
        self.pause(2.5)

        # 5 — fertig lösen
        g4 = zeile(["5x", "=", "30"], ys[3])
        o4 = op(r"|\ :5", ys[3])
        g5 = zeile(["x", "=", "6"], ys[4])
        self.schritt("Zusammenfassen und durch 5 teilen: 5x = 30, also x = 6.")
        self.play(Write(g4))
        self.play(Write(o4))
        self.play(Write(g5))
        self.merksatz(g5)
        self.pause(2.5)

        # 6 — Probe
        probe = formel(r"\frac{6}{2} + \frac{6}{3} = 3 + 2 = 5\ \checkmark", 42, color=GRUEN).move_to(V(3.6, -1.85))
        self.schritt("Probe: 6/2 + 6/3 = 3 + 2 = 5. Stimmt!")
        self.play(Write(probe))
        self.pause(3.5)
