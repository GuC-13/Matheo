from matheo_stil import *

META = {
    "id": "pythagoras-umkehrung",
    "titel": "Umkehrung des Pythagoras – ist das Dreieck rechtwinklig?",
    "lernziele": ["M2K2-2c-1"],
    "uebungen": ["m2-2b-check"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Bei festen Seiten a und b hängt c vom Winkel dazwischen ab. Nur beim rechten Winkel ist c² genau "
                "a² + b²; ist c² kleiner, ist der Winkel spitz, ist c² grösser, ist er stumpf.",
    "merksatz": "Gilt a² + b² = c² (c ist die längste Seite), dann ist das Dreieck rechtwinklig.",
}

S = 0.55                         # Dreieck: Länge einer Einheit
Cp = V(-4.6, -1.3)
Bp = Cp + V(4 * S, 0)
Q = 0.4                          # Vergleichsquadrate: Länge einer Einheit
Y0 = -1.5


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Umkehrung des Satzes von Pythagoras")
        g = ValueTracker(65 * DEGREES)
        Ap = lambda: Cp + 3 * S * V(np.cos(g.get_value()), np.sin(g.get_value()))
        c2 = lambda: 25 - 24 * np.cos(g.get_value())

        # 1 — Scharnier
        dreieck = always_redraw(lambda: Polygon(Cp, Bp, Ap(), color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.4))
        seite_c = always_redraw(lambda: Line(Ap(), Bp, color=ROT, stroke_width=6))
        bogen = always_redraw(lambda: winkelbogen(Cp, Bp, Ap(), 0.5, TINTE, 3))
        la = formel("a = 4", 34).move_to((Cp + Bp) / 2 + V(0, -0.35))
        lb = always_redraw(lambda: formel("b = 3", 34).move_to((Cp + Ap()) / 2 + 0.6 * V(-np.sin(g.get_value()), np.cos(g.get_value()))))
        lc = always_redraw(lambda: formel("c", 36, color=ROT).move_to((Ap() + Bp) / 2 + 0.35 * V(np.sin(g.get_value()) * 0.8 + 0.3, 0.8)))
        gelenk = punkt(Cp, TINTE, 0.1)
        self.schritt("Ein Dreieck mit a = 4 und b = 3. Die beiden Seiten sind wie ein Scharnier verbunden.")
        self.play(FadeIn(dreieck), FadeIn(la, lb), FadeIn(gelenk, bogen))
        self.play(FadeIn(seite_c, lc))
        self.play(g.animate.set_value(100 * DEGREES), run_time=1.5)
        self.play(g.animate.set_value(65 * DEGREES), run_time=1.5)
        self.pause(1)

        # 2 — Vergleichsquadrate
        fest = Square(5 * Q, color=TINTE, stroke_width=4, fill_color=GELB, fill_opacity=0.5).move_to([1.2 + 2.5 * Q, Y0 + 2.5 * Q, 0])
        t_fest = formel("a^2 + b^2 = 25", 36).next_to(fest, DOWN, buff=0.2)
        wachs = always_redraw(lambda: Square(np.sqrt(c2()) * Q, color=TINTE, stroke_width=4, fill_color=ROT, fill_opacity=0.45)
                              .move_to([4.0 + np.sqrt(c2()) * Q / 2, Y0 + np.sqrt(c2()) * Q / 2, 0]))
        t_c = formel("c^2 =", 36).move_to([4.7, Y0 - 0.42, 0])
        zahl = DecimalNumber(c2(), num_decimal_places=1, font_size=36, color=TINTE).next_to(t_c, RIGHT, buff=0.15)
        zahl.add_updater(lambda m: m.set_value(c2()).next_to(t_c, RIGHT, buff=0.15))
        self.schritt("Rechts vergleichen wir: a² + b² = 25 bleibt fest, c² ändert sich mit dem Winkel.")
        self.play(FadeIn(fest), Write(t_fest))
        self.play(FadeIn(wachs), Write(t_c), FadeIn(zahl))
        self.pause(2.5)

        # 3 — spitz
        art = Text("spitzwinklig", font_size=30, color=BLAU).move_to([-3.2, 2.3, 0])
        self.schritt("Kleiner Winkel: c ist kurz. c² ist kleiner als a² + b² – das Dreieck ist spitzwinklig.")
        self.play(g.animate.set_value(50 * DEGREES), FadeIn(art), run_time=2)
        self.pause(2.5)

        # 4 — stumpf
        art2 = Text("stumpfwinklig", font_size=30, color=BLAU).move_to(art)
        self.schritt("Grosser Winkel: c ist lang. c² ist grösser als a² + b² – das Dreieck ist stumpfwinklig.")
        self.play(g.animate.set_value(125 * DEGREES), ReplacementTransform(art, art2), run_time=2.5)
        self.pause(2.5)

        # 5 — genau 90°
        art3 = Text("rechtwinklig", font_size=30, color=ROT).move_to(art)
        self.schritt("Genau bei 90° sind beide Quadrate gleich gross: a² + b² = c².")
        self.play(g.animate.set_value(90 * DEGREES), ReplacementTransform(art2, art3), run_time=2.5)
        rw = rechter_winkel(Cp, Bp, Cp + V(0, 1), 0.3, ROT, 4)
        self.play(FadeOut(bogen), Create(rw), Indicate(fest, color=GELB, scale_factor=1.05), Indicate(wachs, color=ROT, scale_factor=1.05))
        self.pause(2.5)

        # 6 — Umkehrung
        satz = formel(r"a^2 + b^2 = c^2 \ \Rightarrow\ \text{rechter Winkel}", 40).move_to([3.3, 2.0, 0])
        self.schritt("Das ist die Umkehrung: Stimmt die Gleichung, dann ist das Dreieck rechtwinklig.")
        self.play(Write(satz))
        self.merksatz(satz)
        self.pause(3.5)
