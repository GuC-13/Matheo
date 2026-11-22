from matheo_stil import *

META = {
    "id": "flaechenmasse-mal-hundert",
    "titel": "Flächenmasse – warum der Schritt ×100 ist",
    "lernziele": ["M1K3-3c-1"],
    "uebungen": ["3c-area-units"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Ein Quadratdezimeter ist 10 cm lang und 10 cm breit, enthält also 10 · 10 = 100 Quadratzentimeter. "
                "Weil eine Fläche zwei Richtungen hat, ist jeder Schritt ×100.",
    "merksatz": "Flächenmasse: benachbarte Einheiten unterscheiden sich um den Faktor 100 (Komma um zwei Stellen).",
}

Z = 0.4
GX, GY = -5.4, -2.0


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Flächenmasse: warum ×100?")
        X = 3.3
        S = 10 * Z

        # 1 — 1 dm²
        q = Square(S, color=TINTE, stroke_width=5, fill_color=BLAU, fill_opacity=0.25).move_to(V(GX + S / 2, GY + S / 2))
        lu = formel(r"1\ \text{dm}", 38).next_to(q, DOWN, buff=0.2)
        ll = formel(r"1\ \text{dm}", 38).rotate(PI / 2).next_to(q, LEFT, buff=0.2)
        t1 = formel(r"1\ \text{dm}^2", 60).move_to(q)
        self.schritt("Ein Quadrat mit 1 dm Seitenlänge hat den Flächeninhalt 1 dm².")
        self.play(DrawBorderThenFill(q), Write(lu), Write(ll))
        self.play(Write(t1))
        self.pause(2.5)

        # 2 — Seiten teilen
        marken = VGroup(*[Line(V(GX + i * Z, GY - 0.1), V(GX + i * Z, GY + 0.1), stroke_width=3) for i in range(1, 10)],
                        *[Line(V(GX - 0.1, GY + j * Z), V(GX + 0.1, GY + j * Z), stroke_width=3) for j in range(1, 10)])
        lu2 = formel(r"10\ \text{cm}", 38).move_to(lu)
        ll2 = formel(r"10\ \text{cm}", 38).rotate(PI / 2).move_to(ll)
        f1 = formel(r"1\ \text{dm} = 10\ \text{cm}", 44).move_to(V(X, 1.9))
        self.schritt("1 dm sind 10 cm. Wir teilen jede Seite in 10 gleiche Teile.")
        self.play(Create(marken), Write(f1))
        self.play(ReplacementTransform(lu, lu2), ReplacementTransform(ll, ll2))
        self.pause(2.5)

        # 3 — 10 Reihen zu 10 cm²
        reihen = [VGroup(*[Square(Z, color=TINTE, stroke_width=1.5, fill_color=GELB, fill_opacity=0.55)
                           .move_to(V(GX + (i + 0.5) * Z, GY + (j + 0.5) * Z)) for i in range(10)]) for j in range(10)]
        eins = Square(Z, color=ROT, stroke_width=5, fill_color=ROT, fill_opacity=0.6).move_to(V(GX + 9.5 * Z, GY + 0.5 * Z))
        l_eins = formel(r"1\ \text{cm}^2", 36, color=ROT).move_to(V(GX + S + 1.0, GY + 0.5 * Z))
        pfeil = Arrow(l_eins.get_left(), eins.get_right(), buff=0.1, color=ROT, stroke_width=4, max_tip_length_to_length_ratio=0.06)
        self.schritt("Ein kleines Quadrat ist 1 cm². In einer Reihe liegen 10 davon, und es gibt 10 Reihen.")
        self.play(FadeOut(t1), FadeIn(eins), FadeIn(l_eins), Create(pfeil))
        self.play(FadeIn(reihen[0], lag_ratio=0.1)); self.add(eins)
        self.play(*[FadeIn(r, lag_ratio=0.1) for r in reihen[1:]], lag_ratio=0.5, run_time=3)
        self.pause(2.5)

        # 4 — 100
        f2 = formel(r"10 \cdot 10 = 100", 44).move_to(V(X, 0.9))
        f3 = formel(r"1\ \text{dm}^2 = 100\ \text{cm}^2", 50).move_to(V(X, -0.1))
        self.schritt("10 · 10 = 100. Also ist 1 dm² = 100 cm².")
        self.play(Write(f2))
        self.play(Write(f3))
        self.pause(3)

        # 5 — zwei Richtungen
        pf1 = Arrow(V(GX, GY - 0.85), V(GX + S, GY - 0.85), buff=0, color=ROT, stroke_width=5, max_tip_length_to_length_ratio=0.05)
        pf2 = Arrow(V(GX - 0.95, GY), V(GX - 0.95, GY + S), buff=0, color=ROT, stroke_width=5, max_tip_length_to_length_ratio=0.05)
        m1 = formel(r"\cdot 10", 32, color=ROT).next_to(pf1, RIGHT, buff=0.1)
        m2 = formel(r"\cdot 10", 32, color=ROT).next_to(pf2, UP, buff=0.1)
        self.schritt("Bei Längen ist der Schritt ×10. Eine Fläche hat zwei Richtungen – darum ×100.")
        self.play(GrowArrow(pf1), Write(m1))
        self.play(GrowArrow(pf2), Write(m2))
        self.play(Indicate(f1, color=ROT, scale_factor=1.05), Indicate(f3, color=ROT, scale_factor=1.05))
        self.pause(2.5)

        # 6 — jede Stufe
        f4 = formel(r"2.4\ \text{m}^2 = 240\ \text{dm}^2", 44).move_to(V(X, -1.6))
        self.schritt("Das gilt für jede Stufe: Das Komma rückt um zwei Stellen. 2.4 m² = 240 dm².")
        self.play(Write(f4))
        self.merksatz(f4)
        self.pause(3.5)
