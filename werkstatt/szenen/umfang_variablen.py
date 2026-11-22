from matheo_stil import *

META = {
    "id": "umfang-flaeche-variablen",
    "titel": "Umfang und Fläche mit Variablen",
    "lernziele": ["M1K8-8a-3"],
    "uebungen": ["8a-gleichwertig", "8a-klammer"],
    "kernidee": "Auch wenn eine Länge x heisst, rechnet man den Umfang wie immer: alle Seiten addieren. Gleiche "
                "Terme fasst man zusammen. Die Fläche ist Länge mal Breite.",
    "merksatz": "Umfang: alle Seiten addieren und zusammenfassen. Fläche: Länge · Breite.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Umfang und Fläche mit Variablen")
        X = 2.4
        r = Rectangle(width=4.2, height=2.0, color=TINTE, stroke_width=5, fill_color=BLAU, fill_opacity=0.25).move_to(V(-3.6, 0.8))
        lo = formel("x + 4", 38).next_to(r, UP, 0.15)
        lu = formel("x + 4", 38).next_to(r, DOWN, 0.15)
        ll = formel("x", 38).next_to(r, LEFT, 0.2)
        lr = formel("x", 38).next_to(r, RIGHT, 0.2)

        # 1
        self.schritt("Das Rechteck ist x breit und 4 länger, also x + 4 lang.")
        self.play(Create(r), Write(lo), Write(ll))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Umfang = alle vier Seiten zusammenzählen.")
        self.play(Write(lu), Write(lr))
        u1 = formel(r"u = (x + 4) + x + (x + 4) + x", 40).move_to(V(X, 2.0))
        self.play(Write(u1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Zusammenfassen: vier x und zweimal 4.")
        u2 = formel(r"u = 4x + 8", 46, color=ROT).move_to(V(X, 1.2))
        self.play(Write(u2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Fläche = Länge mal Breite.")
        a = formel(r"A = (x + 4) \cdot x = x^2 + 4x", 44, color=BLAU).move_to(V(X, 0.2))
        self.play(Write(a))
        self.pause(2.0)

        # 5
        self.schritt("Probe mit x = 3: Umfang 4 · 3 + 8 = 20, Fläche 7 · 3 = 21.")
        p = formel(r"x = 3:\quad u = 20,\; A = 21", 40, color=VIOLETT).move_to(V(X, -0.7))
        self.play(Write(p))
        self.pause(2.5)

        # 6
        m = Text("Umfang: alle Seiten addieren\nFläche: Länge · Breite", font_size=28).move_to(V(-3.6, -1.8))
        self.schritt("Merke: Für den Umfang alle Seiten addieren und zusammenfassen. Fläche: Länge mal Breite.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
