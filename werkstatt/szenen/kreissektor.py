from matheo_stil import *

META = {
    "id": "kreissektor-anteil",
    "titel": "Kreissektor – welcher Teil vom ganzen Kreis?",
    "lernziele": ["M2K6-6b-1"],
    "uebungen": ["m2-6b-1", "m2-6b-bogen"],
    "kernidee": "Ein Sektor ist ein Teil des Kreises. Sein Anteil ist Winkel : 360°. Fläche und Bogenlänge sind "
                "derselbe Anteil von Kreisfläche und Kreisumfang.",
    "merksatz": "Sektor = Kreis · Winkel : 360°",
}

GOLD = "#C2850C"
R = 2.0
M = V(-4.0, 0.0)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ein Stück vom Kreis")
        X = 2.9
        kreis = Circle(R, color=GRAU, stroke_width=3).move_to(M)
        sek = Sector(radius=R, start_angle=0, angle=PI / 2, arc_center=M, fill_color=ROT, fill_opacity=0.6, stroke_width=0)
        rand = VGroup(Line(M, M + V(R, 0), stroke_width=4), Line(M, M + V(0, R), stroke_width=4))
        lr = formel(r"r = 4\ \text{cm}", 30).move_to(M + V(R / 2, -0.3))
        wb = winkelbogen(M, M + V(1, 0), M + V(0, 1), 0.45, TINTE)
        w = formel(r"90^\circ", 30).move_to(M + V(0.62, 0.62))

        # 1
        self.schritt("Ein Kreisausschnitt heisst Sektor – wie ein Stück Pizza. Hier mit Winkel 90°.")
        self.play(Create(kreis))
        self.play(FadeIn(sek), Create(rand), Write(lr), Create(wb), Write(w))
        self.pause(2.5)

        # 2
        teile = VGroup(DashedLine(M + V(-R, 0), M, color=GRAU), DashedLine(M + V(0, -R), M, color=GRAU))
        a = formel(r"90^\circ : 360^\circ = \frac{1}{4}", 44).move_to(V(X, 2.0))
        self.schritt("Schritt 1: Welcher Teil vom Kreis ist das? 90° von 360°. Das ist ein Viertel.")
        self.play(Create(teile))
        self.play(Write(a))
        self.pause(2.5)

        # 3
        f1 = formel(r"\text{Kreis: } 4 \cdot 4 \cdot \pi \approx 50.3\ \text{cm}^2", 38).move_to(V(X, 0.9))
        f2 = formel(r"\text{Sektor: } 50.3 : 4 \approx 12.6\ \text{cm}^2", 38, color=ROT).move_to(V(X, 0.2))
        self.schritt("Schritt 2: Fläche vom ganzen Kreis: etwa 50.3 cm². Ein Viertel davon: etwa 12.6 cm².")
        self.play(Write(f1))
        self.play(Write(f2))
        self.pause(2.5)

        # 4
        bog = Arc(R, 0, PI / 2, arc_center=M, color=GOLD, stroke_width=8)
        b1 = formel(r"\text{Umfang: } 2 \cdot 4 \cdot \pi \approx 25.1\ \text{cm}", 38).move_to(V(X, -0.8))
        b2 = formel(r"\text{Bogen: } 25.1 : 4 \approx 6.3\ \text{cm}", 38, color=GOLD).move_to(V(X, -1.5))
        self.schritt("Schritt 3: Der Bogen ist ein Viertel vom Umfang: etwa 25.1 : 4 = 6.3 cm.")
        self.play(Create(bog))
        self.play(Write(b1))
        self.play(Write(b2))
        self.pause(2.5)

        # 5
        self.schritt("Merke: Anteil = Winkel : 360°. Fläche und Bogen sind derselbe Teil vom ganzen Kreis.")
        self.merksatz(a)
        self.pause(3.5)
