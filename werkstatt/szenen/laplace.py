from matheo_stil import *

META = {
    "id": "wahrscheinlichkeit-laplace",
    "titel": "Wahrscheinlichkeit: günstige durch mögliche Ergebnisse",
    "lernziele": ["M2K7-7a-1", "M3K6-6a-10"],
    "uebungen": ["m2-7a-1", "m2-7c-laplace", "5-dice"],
    "kernidee": "Sind alle Ergebnisse gleich wahrscheinlich, gilt: Wahrscheinlichkeit = günstige Ergebnisse durch "
                "mögliche Ergebnisse. Man kann sie als Bruch, Dezimalzahl oder in Prozent angeben.",
    "merksatz": "P = günstige : mögliche Ergebnisse. Als Bruch, Dezimalzahl oder Prozent.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wahrscheinlichkeit berechnen")
        X = 3.2
        wuerfel = VGroup(*[VGroup(RoundedRectangle(width=0.75, height=0.75, corner_radius=0.12, color=TINTE, stroke_width=3),
                                  Text(str(i), font_size=30)) for i in range(1, 7)]).arrange(RIGHT, buff=0.2).move_to(V(-3.3, 2.0))

        # 1
        self.schritt("Wie gross ist die Chance, mit einem Würfel eine gerade Zahl zu werfen?")
        self.play(LaggedStart(*[FadeIn(w) for w in wuerfel], lag_ratio=0.15))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Mögliche Ergebnisse zählen: 1 bis 6, also 6.")
        f1 = formel(r"\text{mögliche: } 6", 40).move_to(V(X, 2.1))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Günstige Ergebnisse zählen: 2, 4 und 6, also 3.")
        self.play(*[wuerfel[i][0].animate.set_fill(GRUEN, 0.5) for i in (1, 3, 5)])
        f2 = formel(r"\text{günstige: } 3", 40, color=GRUEN).move_to(V(X, 1.4))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Günstige durch mögliche: 3 von 6. Das ist ein Halb, 0,5 oder 50 %.")
        p = MathTex(r"P = \frac{3}{6} = \frac{1}{2} = 0{,}5 = 50\,\%", font_size=52, color=BLAU).move_to(V(-2.6, 0.4))
        self.play(Write(p), run_time=2.0)
        self.pause(2.0)

        # 5
        self.schritt("Noch ein Beispiel: Ein Glücksrad hat 8 gleiche Felder, 3 davon rot. P(rot) = 3/8 = 37,5 %.")
        M = V(-4.6, -1.5)
        rad = VGroup(*[Sector(radius=0.9, start_angle=i * TAU / 8, angle=TAU / 8, arc_center=M,
                              color=(ROT if i < 3 else GELB), fill_opacity=0.6, stroke_color=TINTE, stroke_width=2) for i in range(8)])
        self.play(FadeIn(rad))
        p2 = MathTex(r"P(\text{rot}) = \frac{3}{8} = 0{,}375 = 37{,}5\,\%", font_size=44, color=ROT).move_to(V(-0.4, -1.5))
        self.play(Write(p2))
        self.pause(2.5)

        # 6
        m = Text("P = günstige : mögliche", font_size=30).move_to(V(X + 0.6, -0.6))
        m.move_to(V(4.1, -0.3))
        self.schritt("Merke: Wahrscheinlichkeit = günstige durch mögliche Ergebnisse.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
