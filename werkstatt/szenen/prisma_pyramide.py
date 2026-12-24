from matheo_stil import *

META = {
    "id": "prisma-pyramide-erkennen",
    "titel": "Prisma oder Pyramide? – Grundfläche, Deckfläche, Seitenflächen",
    "lernziele": ["M1K4-4a-3", "M2K4-4a-1", "M2K4-4c-1"],
    "uebungen": ["4a-klassify", "4a-faces", "4a-edges"],
    "kernidee": "Ein Prisma hat zwei gleiche, parallele Flächen (Grund- und Deckfläche) und Rechtecke als "
                "Seitenflächen. Eine Pyramide hat nur eine Grundfläche und Dreiecke, die sich in der Spitze treffen. "
                "Benannt werden beide nach der Form der Grundfläche.",
    "merksatz": "Prisma: Grund- und Deckfläche gleich, Seiten sind Rechtecke. Pyramide: Dreiecke bis zur Spitze.",
}


def P(x, y, z, o):
    """Schrägbild: Tiefe y geht schräg nach hinten oben."""
    return o + V(x + 0.5 * y, z + 0.35 * y)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Prisma oder Pyramide?")
        o1, o2 = V(-5.2, -1.2), V(0.4, -1.2)
        g = [(0, 0), (2.4, 0), (0.9, 1.8)]
        H = 2.4
        unten = [P(x, y, 0, o1) for x, y in g]
        oben = [P(x, y, H, o1) for x, y in g]
        grund = Polygon(*unten, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.55)
        deck = Polygon(*oben, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.55)
        seiten = VGroup(*[Polygon(unten[i], unten[(i + 1) % 3], oben[(i + 1) % 3], oben[i], color=TINTE, stroke_width=3,
                                  fill_color=GRUEN, fill_opacity=0.25) for i in (0, 1)])

        # 1
        self.schritt("Links ein Prisma. Unten und oben liegen zwei gleiche Dreiecke: Grundfläche und Deckfläche.")
        self.play(FadeIn(seiten), FadeIn(grund), FadeIn(deck))
        lg = Text("Grundfläche", font_size=22, color=BLAU).move_to(V(-4.0, -2.0))
        ld = Text("Deckfläche", font_size=22, color=BLAU).move_to(V(-4.0, 2.45))
        self.play(FadeIn(lg), FadeIn(ld))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Die Seitenflächen eines Prismas sind Rechtecke.")
        self.play(seiten.animate.set_fill(GRUEN, 0.6))
        ls = Text("Seitenflächen:\nRechtecke", font_size=22, color=GRUEN).move_to(V(-1.6, 0.4))
        self.play(FadeIn(ls))
        self.pause(2.0)

        # 3
        q = [(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)]
        ub = [P(x, y, 0, o2) for x, y in q]
        S = P(1.2, 1.2, 2.7, o2)
        g2 = Polygon(*ub, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.55)
        dr = VGroup(*[Polygon(ub[i], ub[(i + 1) % 4], S, color=TINTE, stroke_width=3, fill_color=ROT, fill_opacity=0.25)
                      for i in (0, 1)])
        self.schritt("Schritt 2: Rechts eine Pyramide. Sie hat nur eine Grundfläche – oben ist eine Spitze.")
        self.play(FadeIn(g2), FadeIn(dr))
        self.play(FadeIn(punkt(S, ROT, 0.09)), FadeIn(Text("Spitze", font_size=22, color=ROT).next_to(S, UP, 0.15)))
        self.play(dr.animate.set_fill(ROT, 0.55))
        ls2 = Text("Seitenflächen:\nDreiecke", font_size=22, color=ROT).move_to(V(4.9, 0.6))
        self.play(FadeIn(ls2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Namen nach der Grundfläche: dreiseitiges Prisma, quadratische Pyramide.")
        n1 = Text("dreiseitiges Prisma", font_size=30, weight=BOLD).move_to(V(-3.9, 2.95) + V(0, -0.0))
        n1.move_to(V(-3.9, -2.55))
        n2 = Text("quadratische Pyramide", font_size=30, weight=BOLD).move_to(V(2.3, -2.55))
        self.play(FadeOut(lg), Write(n1), Write(n2))
        self.pause(3.0)

        # 5
        m = Text("Prisma: 2 gleiche Flächen + Rechtecke\nPyramide: 1 Grundfläche + Dreiecke", font_size=26).move_to(V(0, -2.2))
        self.schritt("Merke: Prisma – zwei gleiche Flächen und Rechtecke. Pyramide – Dreiecke bis zur Spitze.")
        self.play(FadeOut(n1), FadeOut(n2), FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
