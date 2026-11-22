from matheo_stil import *

META = {
    "id": "produktgleichung",
    "titel": "Produktgleichung – umgekehrt proportionale Sachaufgaben",
    "lernziele": ["M2K3-3c-4"],
    "uebungen": ["m2-3c-sach", "m2-3c-1"],
    "kernidee": "Bei umgekehrt proportionalen Grössen bleibt das Produkt gleich: 6 Personen · 10 Tage = 4 Personen · "
                "x Tage. Danach prüfen, ob das Ergebnis Sinn ergibt: Weniger Personen brauchen länger.",
    "merksatz": "Umgekehrt proportional: Produkt bleibt gleich. Ergebnis auf Sinn prüfen!",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Produktgleichung")
        X = 3.4

        # 1
        self.schritt("6 Personen streichen einen Zaun in 10 Tagen. Wie lange brauchen 4 Personen?")
        t = VGroup(Text("6 Personen  →  10 Tage", font_size=32), Text("4 Personen  →  x Tage", font_size=32, color=BLAU)
                   ).arrange(DOWN, buff=0.4).move_to(V(-3.3, 1.7))
        self.play(FadeIn(t))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Die ganze Arbeit bleibt gleich: 6 · 10 = 60 Personentage.")
        k = VGroup(*[Square(0.22, stroke_width=1, color=TINTE, fill_color=GELB, fill_opacity=0.6) for _ in range(60)]
                   ).arrange_in_grid(6, 10, buff=0.03).move_to(V(-3.3, -0.4))
        self.play(LaggedStart(*[FadeIn(q) for q in k], lag_ratio=0.02))
        g = formel(r"6 \cdot 10 = 60", 44).move_to(V(X, 1.9))
        self.play(Write(g))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Das Produkt bleibt gleich. Also: 4 · x = 60.")
        k2 = k.copy()
        self.play(k.animate.arrange_in_grid(4, 15, buff=0.03).move_to(V(-3.3, -0.4)))
        g2 = formel(r"4 \cdot x = 60", 44, color=BLAU).move_to(V(X, 1.0))
        self.play(Write(g2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Durch 4 teilen. 4 Personen brauchen 15 Tage.")
        e = formel(r"x = 60 : 4 = 15", 48, color=GRUEN).move_to(V(X, 0.1))
        self.play(Write(e))
        self.pause(2.0)

        # 5
        self.schritt("Ergibt das Sinn? Weniger Personen brauchen länger. 15 Tage sind mehr als 10 – passt!")
        s = Text("weniger Personen → mehr Tage ✓", font_size=26, color=VIOLETT).move_to(V(X, -0.8))
        self.play(FadeIn(s))
        self.pause(2.0)

        # 6
        m = Text("Umgekehrt proportional:\nProdukt bleibt gleich", font_size=28).move_to(V(X, -2.0))
        self.schritt("Merke: Bei umgekehrt proportionalen Grössen bleibt das Produkt gleich. Ergebnis prüfen!")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
