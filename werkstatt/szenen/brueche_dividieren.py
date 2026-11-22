from matheo_stil import *

META = {
    "id": "brueche-dividieren",
    "titel": "Brüche dividieren – wie oft passt es hinein?",
    "lernziele": ["M2K1-1b-5"],
    "uebungen": ["m2-1b-div"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Dividieren fragt: Wie oft passt der Teiler hinein? In jedes Ganze passen 4 Viertel, darum ist "
                "«durch 1/4» dasselbe wie «mal 4». Allgemein multipliziert man mit dem Kehrwert.",
    "merksatz": "Durch einen Bruch dividieren heisst mit seinem Kehrwert multiplizieren.",
}

X0, Y0, E, H = -6.4, -0.6, 2.0, 0.9      # drei Ganze
LUE = 0.25


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Brüche dividieren")
        X = 3.9

        # 1 — Division als Hineinpassen
        ey = 1.75
        sechs = VGroup(*[kasten(X0 + i * 0.62, ey, 0.62, 0.5, [BLAU, GELB, GRUEN][i // 2], 0.6, randbreite=2) for i in range(6)])
        f0 = formel(r"6 : 2 = 3", 44).next_to(sechs, RIGHT, buff=0.5)
        self.schritt("Dividieren heisst: Wie oft passt es hinein? 6 : 2 = 3, denn 2 passt dreimal in 6.")
        self.play(FadeIn(sechs, lag_ratio=0.15), Write(f0))
        self.pause(3)

        # 2 — 3 : 1/4
        gx = lambda g: X0 + g * (E + LUE)
        ganze = VGroup(*[kasten(gx(g), Y0, E, H, randbreite=4) for g in range(3)])
        namen = VGroup(*[formel("1", 34).move_to(V(gx(g) + E / 2, Y0 + H + 0.3)) for g in range(3)])
        f1 = formel(r"3 : \frac{1}{4} = \ ?", 50).move_to(V(X, 1.9))
        self.schritt("Genauso bei Brüchen: 3 : 1/4. Wie oft passt ein Viertel in 3 Ganze?")
        self.play(Create(ganze), FadeIn(namen), Write(f1))
        self.pause(2.5)

        # 3 — 12 Viertel
        viertel = [kasten(gx(g) + k * E / 4, Y0, E / 4, H, BLAU, 0.5, randbreite=2) for g in range(3) for k in range(4)]
        zahlen = [formel(str(i + 1), 26).move_to(v) for i, v in enumerate(viertel)]
        f2 = formel(r"3 : \frac{1}{4} = 3 \cdot 4 = 12", 46).move_to(V(X, 1.9))
        self.schritt("In jedem Ganzen stecken 4 Viertel. In 3 Ganzen sind es 3 · 4 = 12.")
        self.play(*[FadeIn(v) for v in viertel], run_time=1.2)
        self.play(*[FadeIn(z) for z in zahlen], lag_ratio=0.1, run_time=1.8)
        self.play(ReplacementTransform(f1, f2))
        self.pause(3)

        # 4 — Kehrwert
        k = formel(r"\frac{1}{4} \ \longleftrightarrow\ \frac{4}{1}", 44, color=ROT).move_to(V(X, 0.6))
        kt = Text("Kehrwert", font_size=26, color=ROT).next_to(k, DOWN, buff=0.15)
        self.schritt("Durch 1/4 teilen ist dasselbe wie mal 4 rechnen – mit dem Kehrwert von 1/4.")
        self.play(Write(k), FadeIn(kt))
        self.pause(3)

        # 5 — 3 : 3/4
        farben = [GELB, GRUEN, ROT, VIOLETT]
        f3 = formel(r"3 : \frac{3}{4} = 3 \cdot \frac{4}{3} = 4", 46).move_to(V(X, -1.0))
        self.schritt("3 : 3/4: Jetzt sind die Stücke drei Viertel gross. Davon passen nur 4 hinein.")
        self.play(*[FadeOut(z) for z in zahlen])
        for n in range(4):
            self.play(*[viertel[3 * n + j].animate.set_fill(farben[n], 0.7) for j in range(3)], run_time=0.6)
        self.play(Write(f3))
        self.pause(3)

        # 6 — Merksatz
        merk = formel(r"\frac{a}{b} : \frac{c}{d} = \frac{a}{b} \cdot \frac{d}{c}", 48).move_to(V(-2.9, -2.1))
        self.schritt("Allgemein: Durch einen Bruch dividieren heisst mit dem Kehrwert multiplizieren.")
        self.play(Write(merk))
        self.merksatz(merk)
        self.pause(3.5)
