from matheo_stil import *

META = {
    "id": "celsius-fahrenheit",
    "titel": "Celsius und Fahrenheit umrechnen – mit einem Term",
    "lernziele": ["M1K6-6c-3"],
    "uebungen": ["6c-fahrenheit"],
    "kernidee": "Von Celsius nach Fahrenheit: F = 1,8 · C + 32. Zurück rechnet man umgekehrt: zuerst minus 32, "
                "dann durch 1,8. Windchill: Bei Wind fühlt sich die Temperatur tiefer an.",
    "merksatz": "°C → °F: mal 1,8, plus 32. °F → °C: minus 32, durch 1,8.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Celsius und Fahrenheit")
        X = 2.6
        # Thermometer
        th = RoundedRectangle(width=0.5, height=4.6, corner_radius=0.25, color=TINTE, stroke_width=3).move_to(V(-4.6, 0.2))
        kugel = Circle(0.4, color=TINTE, stroke_width=3, fill_color=ROT, fill_opacity=1).move_to(V(-4.6, -2.25))
        saeule = Rectangle(width=0.26, height=2.4, stroke_width=0, fill_color=ROT, fill_opacity=1).move_to(V(-4.6, -0.9))
        skc = VGroup(*[VGroup(Line(V(-4.95, y), V(-4.85, y), color=TINTE), Text(t, font_size=20).move_to(V(-5.5, y)))
                       for y, t in ((-1.9, "0 °C"), (-0.1, "20 °C"), (1.7, "40 °C"))])
        skf = VGroup(*[VGroup(Line(V(-4.35, y), V(-4.25, y), color=TINTE), Text(t, font_size=20).move_to(V(-3.6, y)))
                       for y, t in ((-1.9, "32 °F"), (-0.1, "68 °F"), (1.7, "104 °F"))])

        # 1
        self.schritt("In den USA misst man in Fahrenheit (°F), bei uns in Celsius (°C).")
        self.play(FadeIn(th), FadeIn(kugel), FadeIn(saeule), FadeIn(skc), FadeIn(skf))
        self.pause(2.0)

        # 2
        self.schritt("Für die Umrechnung gibt es einen Term: F = 1,8 · C + 32.")
        t = formel(r"F = 1{,}8 \cdot C + 32", 50, color=BLAU).move_to(V(X, 2.0))
        self.play(Write(t))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 1: 20 °C einsetzen. Zuerst mal 1,8, dann plus 32. Das gibt 68 °F.")
        f1 = formel(r"F = 1{,}8 \cdot 20 + 32 = 36 + 32 = 68", 40).move_to(V(X, 1.0))
        self.play(Write(f1), run_time=2.0)
        self.play(Indicate(skf[1], color=ROT))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 2: Zurück von 50 °F: alles umgekehrt. Zuerst minus 32, dann durch 1,8.")
        f2 = formel(r"C = (50 - 32) : 1{,}8 = 18 : 1{,}8 = 10", 40, color=GRUEN).move_to(V(X, 0.0))
        self.play(Write(f2), run_time=2.0)
        self.pause(2.5)

        # 5
        self.schritt("Schritt 3: Windchill. Bei starkem Wind fühlen sich −5 °C an wie etwa −13 °C.")
        w = Text("−5 °C + Wind ≈ gefühlt −13 °C", font_size=28, color=VIOLETT).move_to(V(X, -1.0))
        self.play(FadeIn(w))
        self.pause(2.5)

        # 6
        m = Text("°C → °F: mal 1,8, plus 32\n°F → °C: minus 32, durch 1,8", font_size=28).move_to(V(X, -2.2))
        self.schritt("Merke: Hin mal 1,8 plus 32. Zurück minus 32, dann durch 1,8.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
