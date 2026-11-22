from matheo_stil import *

META = {
    "id": "formel-umstellen",
    "titel": "Formel umstellen – die gesuchte Grösse allein",
    "lernziele": ["M3K6-6a-6", "M1K8-8b-3", "M3K7-7a-1"],
    "uebungen": ["m3-7a-formel", "8b-formel"],
    "kernidee": "Eine Formel stellt man um wie eine Gleichung: Was mit der gesuchten Grösse gemacht wird, "
                "macht man auf beiden Seiten rückgängig (mal → durch).",
    "merksatz": "A = l · b → b = A : l (auf beiden Seiten durch l teilen)",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Eine Formel umstellen")
        X = 2.8
        r = Rectangle(width=3.0, height=2.0, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.35).move_to(V(-4.2, 0.4))
        ll = formel("l", 40).next_to(r, DOWN, buff=0.15)
        lb = formel("b", 40, color=ROT).next_to(r, LEFT, buff=0.2)
        la = formel("A", 44).move_to(r.get_center())
        f1 = MathTex("A", "=", "l", r"\cdot", "b", font_size=56).move_to(V(X, 2.0))
        f1[4].set_color(ROT)

        # 1
        self.schritt("Fläche vom Rechteck: A = l · b. Wir suchen aber die Breite b.")
        self.play(FadeIn(r), Write(ll), Write(lb), Write(la))
        self.play(Write(f1))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Was passiert mit b? Es wird mit l malgenommen.")
        self.play(Indicate(VGroup(f1[2], f1[3]), color=VIOLETT))
        self.pause(2.0)

        # 3
        f2 = MathTex("A", ":", "l", "=", "l", r"\cdot", "b", ":", "l", font_size=56).move_to(V(X, 0.7))
        f2[6].set_color(ROT)
        for i in (1, 2, 7, 8):
            f2[i].set_color(VIOLETT)
        self.schritt("Schritt 2: Das Gegenteil von «mal l» ist «durch l». Auf beiden Seiten durch l teilen.")
        self.play(TransformFromCopy(f1, VGroup(f2[0], f2[3], f2[4], f2[5], f2[6])))
        self.play(Write(VGroup(f2[1], f2[2])), Write(VGroup(f2[7], f2[8])))
        self.pause(2.5)

        # 4
        weg = VGroup(streichen(f2[4]), streichen(f2[8]))
        f3 = MathTex("b", "=", "A", ":", "l", font_size=60).move_to(V(X, -0.6))
        f3[0].set_color(ROT)
        self.schritt("Rechts heben sich «mal l» und «durch l» auf. Es bleibt: b = A : l.")
        self.play(Create(weg))
        self.play(Write(f3))
        self.pause(2.5)

        # 5
        bsp = formel(r"A = 24\ \text{cm}^2,\ l = 6\ \text{cm}: \quad b = 24 : 6 = 4\ \text{cm}", 38, color=GOLD).move_to(V(X - 0.3, -1.8))
        self.schritt("Beispiel: A = 24 cm² und l = 6 cm. Dann ist b = 24 : 6 = 4 cm.")
        self.play(Write(bsp))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Was mit der gesuchten Grösse passiert, machst du auf beiden Seiten rückgängig.")
        self.merksatz(f3, ROT)
        self.pause(3.5)
