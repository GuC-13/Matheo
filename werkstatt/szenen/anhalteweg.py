from matheo_stil import *

META = {
    "id": "anhalteweg",
    "titel": "Reaktionsweg, Bremsweg, Anhalteweg – mit Faustregeln",
    "lernziele": ["M2K9-9a-4"],
    "uebungen": ["m2-9a-anhalteweg"],
    "kernidee": "Faustregeln: Reaktionsweg = (Tempo : 10) · 3. Bremsweg = (Tempo : 10)². Anhalteweg = Reaktionsweg "
                "+ Bremsweg. Bei 50 km/h: 15 m + 25 m = 40 m. Doppeltes Tempo heisst vierfacher Bremsweg.",
    "merksatz": "Reaktionsweg = (v : 10) · 3. Bremsweg = (v : 10)². Anhalteweg = beide zusammen.",
}

K = 0.25


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie lang ist der Anhalteweg?")
        X = 3.2
        strasse = Line(V(-6.3, -0.2), V(6.3, -0.2), color=GRAU, stroke_width=4)
        auto = RoundedRectangle(width=0.9, height=0.45, corner_radius=0.12, color=TINTE, fill_color=BLAU, fill_opacity=0.8).move_to(V(-5.5 - 0.45, 0.05))

        # 1
        self.schritt("Ein Auto fährt 50 km/h. Plötzlich springt ein Ball auf die Strasse.")
        self.play(Create(strasse), FadeIn(auto))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Bis der Fuss bremst, fährt es weiter: (50 : 10) · 3 = 15 m.")
        r = Rectangle(width=15 * K, height=0.35, stroke_width=0, fill_color=GELB, fill_opacity=0.7).move_to(V(-5.5 + 15 * K / 2, -0.55))
        self.play(GrowFromEdge(r, LEFT), auto.animate.shift(RIGHT * 15 * K), run_time=1.5)
        f1 = formel(r"\text{Reaktionsweg} = 5 \cdot 3 = 15 \text{ m}", 38).move_to(V(-2.2, 1.9))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Jetzt bremst es. Bremsweg = (50 : 10)² = 5 · 5 = 25 m.")
        b = Rectangle(width=25 * K, height=0.35, stroke_width=0, fill_color=ROT, fill_opacity=0.7)
        b.next_to(r, RIGHT, 0)
        self.play(GrowFromEdge(b, LEFT), auto.animate.shift(RIGHT * 25 * K), run_time=1.5, rate_func=rush_from)
        f2 = formel(r"\text{Bremsweg} = 5^2 = 25 \text{ m}", 38, color=ROT).move_to(V(-2.2, 1.1))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Anhalteweg = Reaktionsweg + Bremsweg = 40 m.")
        f3 = formel(r"\text{Anhalteweg} = 15 + 25 = 40 \text{ m}", 40, color=GRUEN).move_to(V(-2.6, -1.3))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        self.schritt("Bei 100 km/h wird der Bremsweg viermal so lang: 10² = 100 m!")
        f4 = formel(r"100\,\tfrac{\text{km}}{\text{h}}:\; 10^2 = 100 \text{ m}", 38, color=VIOLETT).move_to(V(X, 1.5))
        self.play(Write(f4))
        self.pause(2.0)

        # 6
        m = Text("Reaktionsweg = (v : 10) · 3\nBremsweg = (v : 10)²", font_size=28).move_to(V(X, -2.3))
        m.move_to(V(3.4, -2.1))
        self.schritt("Merke: Reaktionsweg = (Tempo : 10) · 3. Bremsweg = (Tempo : 10)².")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
