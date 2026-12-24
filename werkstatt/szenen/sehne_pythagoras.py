from matheo_stil import *

META = {
    "id": "sehne-tangente-pythagoras",
    "titel": "Sehnen mit Pythagoras berechnen",
    "lernziele": ["M2K6-6b-3"],
    "uebungen": ["m2-2a-1", "m2-2b-1"],
    "kernidee": "Der Radius zu einem Sehnenende, der Abstand vom Mittelpunkt und die halbe Sehne bilden ein "
                "rechtwinkliges Dreieck. Mit Pythagoras findet man die halbe Sehne. Auch Tangente und Radius "
                "stehen senkrecht aufeinander.",
    "merksatz": "Radius, Abstand und halbe Sehne bilden ein rechtwinkliges Dreieck.",
}

M = V(-3.4, -0.1)
K = 0.42


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Sehnen mit Pythagoras")
        X = 3.3
        k = Circle(5 * K, color=TINTE, stroke_width=4).move_to(M)
        A, B = M + K * V(-4, -3), M + K * V(4, -3)
        F = M + K * V(0, -3)
        s = Line(A, B, color=BLAU, stroke_width=5)

        # 1
        self.schritt("Ein Kreis hat den Radius 5 cm. Eine Sehne ist 3 cm vom Mittelpunkt entfernt. Wie lang ist sie?")
        self.play(Create(k), FadeIn(punkt(M, TINTE, 0.08)), Write(formel("M", 30).next_to(M, UP, 0.2)))
        self.play(Create(s), Write(formel("A", 30).next_to(A, DL, 0.05)), Write(formel("B", 30).next_to(B, DR, 0.05)))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Vom Mittelpunkt senkrecht zur Sehne (3 cm) und zum Ende B (Radius 5 cm).")
        mf = Line(M, F, color=ROT, stroke_width=4)
        mb = Line(M, B, color=GRUEN, stroke_width=4)
        self.play(Create(mf), Create(mb))
        self.play(Create(rechter_winkel(F, B, M, 0.22)))
        self.play(Write(formel("3", 30, color=ROT).next_to(mf, LEFT, 0.1)),
                  Write(formel("5", 30, color=GRUEN).move_to((M + B) / 2 + V(0.25, 0.2))))
        dr = Polygon(M, F, B, stroke_width=0, fill_color=GELB, fill_opacity=0.4)
        self.play(FadeIn(dr))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Im rechtwinkligen Dreieck gilt Pythagoras. Die halbe Sehne ist 4 cm.")
        f1 = formel(r"x^2 + 3^2 = 5^2", 44).move_to(V(X, 2.0))
        f2 = formel(r"x^2 = 25 - 9 = 16", 44).move_to(V(X, 1.2))
        f3 = formel(r"x = 4", 44, color=BLAU).move_to(V(X, 0.4))
        self.play(Write(f1))
        self.play(Write(f2))
        self.play(Write(f3))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Die ganze Sehne ist doppelt so lang: 8 cm.")
        f4 = formel(r"\overline{AB} = 2 \cdot 4 = 8 \text{ cm}", 44, color=GRUEN).move_to(V(X, -0.35))
        self.play(Write(f4))
        self.pause(2.0)

        # 5
        m = Text("Radius, Abstand und\nhalbe Sehne: rechtwinkliges\nDreieck → Pythagoras", font_size=26).move_to(V(X, -1.9))
        self.schritt("Merke: Radius, Abstand und halbe Sehne bilden ein rechtwinkliges Dreieck. Dann hilft Pythagoras.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
