from matheo_stil import *

META = {
    "id": "prisma-oberflaeche-netz",
    "titel": "Oberfläche des Prismas – mit dem Netz",
    "lernziele": ["M2K4-4b-2", "M2K4-4b-3"],
    "uebungen": ["m2-4b-1", "m2-4b-dreieck"],
    "kernidee": "Im Netz sieht man: Der Mantel ist ein Rechteck aus Umfang der Grundfläche mal Höhe. "
                "Dazu kommen Grund- und Deckfläche.",
    "merksatz": "M = Umfang · h, O = 2 · G + M",
}

E = 0.45                  # 1 cm
GOLD = "#C2850C"
X0, Y0 = -6.3, -1.1       # linke untere Ecke des Mantels
H = 5 * E
xs = [X0, X0 + 3 * E, X0 + 7 * E, X0 + 12 * E]     # Kanten: 3 | 4 | 5


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Oberfläche des Prismas")
        X = 3.6
        rechtecke = VGroup(*[Polygon(V(xs[i], Y0), V(xs[i + 1], Y0), V(xs[i + 1], Y0 + H), V(xs[i], Y0 + H),
                                     color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.35) for i in range(3)])
        oben = Polygon(V(xs[1], Y0 + H), V(xs[2], Y0 + H), V(xs[1], Y0 + H + 3 * E),
                       color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.5)
        unten = Polygon(V(xs[1], Y0), V(xs[2], Y0), V(xs[1], Y0 - 3 * E),
                        color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.5)
        breiten = VGroup(*[formel(t, 30).move_to(V((xs[i] + xs[i + 1]) / 2, Y0 + H / 2)) for i, t in enumerate("345")])
        hoehe = formel(r"h = 5", 30, color=ROT).move_to(V(xs[3] + 0.6, Y0 + H / 2))

        # 1
        self.schritt("Ein Prisma mit einem Dreieck als Grundfläche. Wir klappen es auf: das Netz.")
        self.play(FadeIn(rechtecke), FadeIn(oben), FadeIn(unten), run_time=1.5)
        self.play(Write(breiten), Write(hoehe))
        self.pause(2.5)

        # 2
        rahmen = Rectangle(width=12 * E, height=H, color=ROT, stroke_width=5).move_to(V(X0 + 6 * E, Y0 + H / 2))
        self.schritt("Schritt 1: Die 3 Rechtecke liegen nebeneinander. Zusammen sind sie der Mantel.")
        self.play(Create(rahmen))
        self.pause(2.5)

        # 3
        m = formel(r"M = (3 + 4 + 5) \cdot 5 = 60", 40, color=BLAU).move_to(V(X, 2.0))
        self.schritt("Der Mantel ist so lang wie der Umfang des Dreiecks: (3 + 4 + 5) · 5 = 60 cm².")
        self.play(Write(m))
        self.pause(2.5)

        # 4
        g = formel(r"G = 3 \cdot 4 : 2 = 6", 40, color=GRUEN).move_to(V(X, 0.9))
        self.schritt("Schritt 2: Oben und unten je ein Dreieck. Jedes hat 3 · 4 : 2 = 6 cm².")
        self.play(Indicate(oben, color=GRUEN), Indicate(unten, color=GRUEN))
        self.play(Write(g))
        self.pause(2.5)

        # 5
        o = formel(r"O = 60 + 6 + 6 = 72\ \text{cm}^2", 42, color=GOLD).move_to(V(X, -0.2))
        self.schritt("Schritt 3: Alles zusammenzählen: 60 + 6 + 6 = 72 cm². Das ist die Oberfläche.")
        self.play(Write(o))
        self.pause(2.5)

        # 6
        f = formel(r"O = 2 \cdot G + M", 48).move_to(V(X, -1.4))
        self.schritt("Merke: Oberfläche = 2 · Grundfläche + Mantel. Mantel = Umfang · Höhe.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
