from matheo_stil import *

META = {
    "id": "spiegelzentrum-finden",
    "titel": "Das Spiegelzentrum finden – zwei Verbindungslinien kreuzen",
    "lernziele": ["M1K1-1d-2"],
    "uebungen": ["1d-spiegelzentrum", "1d-1"],
    "kernidee": "Bei einer Punktspiegelung geht jede Verbindung Punkt–Bildpunkt durch das Zentrum Z und wird dort "
                "halbiert. Zwei Verbindungen genügen: Ihr Schnittpunkt ist Z. Zwei Achsenspiegelungen an "
                "senkrechten Achsen ergeben zusammen eine Punktspiegelung.",
    "merksatz": "Verbinde A mit A' und B mit B'. Der Schnittpunkt ist das Zentrum Z.",
}

Z = V(-2.7, 0.0)
P = {"A": V(-5.4, 1.2), "B": V(-3.8, 2.2), "C": V(-4.4, 0.4)}
BILD = {k: 2 * Z - p for k, p in P.items()}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wo ist das Spiegelzentrum?")
        X = 3.7
        d1 = Polygon(*P.values(), color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.45)
        d2 = Polygon(*BILD.values(), color=TINTE, stroke_width=4, fill_color=GRUEN, fill_opacity=0.45)
        off = {"A": V(-0.35, 0), "B": V(0, 0.35), "C": V(0.1, -0.38)}
        l1 = VGroup(*[formel(k, 32).move_to(p + off[k]) for k, p in P.items()])
        l2 = VGroup(*[formel(k + "'", 32).move_to(BILD[k] - off[k] * 1.1) for k in P])

        # 1
        self.schritt("Das grüne Dreieck ist am Punkt gespiegelt – es steht auf dem Kopf. Wo ist das Zentrum Z?")
        self.play(FadeIn(d1), FadeIn(d2), Write(l1), Write(l2))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: A mit A' verbinden.")
        aa = Line(P["A"], BILD["A"], color=GRAU, stroke_width=3)
        self.play(Create(aa))
        self.pause(1.2)

        # 3
        self.schritt("Schritt 2: B mit B' verbinden. Wo sich die zwei Linien kreuzen, liegt Z.")
        bb = Line(P["B"], BILD["B"], color=GRAU, stroke_width=3)
        self.play(Create(bb))
        self.play(FadeIn(punkt(Z, ROT, 0.11)), Write(formel("Z", 36, color=ROT).move_to(Z + V(-0.35, -0.38))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Kontrolle. Z liegt genau in der Mitte: A bis Z ist gleich lang wie Z bis A'.")
        s1 = Line(P["A"], Z, color=VIOLETT, stroke_width=6)
        s2 = Line(Z, BILD["A"], color=VIOLETT, stroke_width=6)
        self.play(Create(s1))
        self.play(Create(s2))
        f = formel(r"\overline{AZ} = \overline{ZA'}", 42, color=VIOLETT).move_to(V(X, 1.8))
        self.play(Write(f))
        self.pause(2.5)

        # 5
        self.schritt("Übrigens: Zwei Spiegelungen an senkrechten Achsen durch Z ergeben dieselbe Punktspiegelung.")
        a1 = DashedLine(Z + V(-0.95, 0), Z + V(0.95, 0), color=ROT, stroke_width=3)
        a2 = DashedLine(Z + V(0, -0.95), Z + V(0, 0.95), color=ROT, stroke_width=3)
        self.play(Create(a1), Create(a2))
        self.play(Create(rechter_winkel(Z, Z + V(1, 0), Z + V(0, 1), 0.25, ROT)))
        self.pause(3.0)

        # 6
        m = Text("A mit A' verbinden,\nB mit B' verbinden:\nder Kreuzpunkt ist Z.", font_size=28).move_to(V(X, -0.3))
        self.schritt("Merke: Verbinde A mit A' und B mit B'. Der Schnittpunkt ist das Spiegelzentrum Z.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
