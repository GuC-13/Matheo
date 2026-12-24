from matheo_stil import *

META = {
    "id": "wuerfelnetz",
    "titel": "Ist das ein Würfelnetz? – so prüfst du es",
    "lernziele": ["M1K4-4a-2"],
    "uebungen": ["4a-faces", "4a-klassify"],
    "kernidee": "Ein Würfelnetz besteht aus 6 Quadraten. Es darf keinen 2×2-Block und keine Reihe mit mehr als "
                "4 Quadraten haben, und beim Falten darf keine Fläche doppelt sein. Gegenüberliegende Flächen berühren sich im Netz nie.",
    "merksatz": "6 Quadrate, kein 2×2-Block, höchstens 4 in einer Reihe, beim Falten keine Fläche doppelt.",
}

S = 0.85


def netz(felder, x0, y0, farben=None):
    g = VGroup()
    for i, (c, r) in enumerate(felder):
        f = farben[i] if farben else BLAU
        g.add(Square(S, color=TINTE, stroke_width=3, fill_color=f, fill_opacity=0.55).move_to(V(x0 + c * S, y0 - r * S)))
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ist das ein Würfelnetz?")
        X = 3.6
        kreuz = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
        farben = [GELB, ROT, BLAU, ROT, BLAU, GELB]

        # 1
        self.schritt("Ein Würfel hat 6 gleiche Quadrate. Schneidet man ihn auf, entsteht ein Netz.")
        n1 = netz(kreuz, -5.6, 2.1)
        self.play(LaggedStart(*[FadeIn(q) for q in n1], lag_ratio=0.15))
        nummern = VGroup(*[Text(str(i + 1), font_size=26).move_to(q) for i, q in enumerate(n1)])
        self.play(FadeIn(nummern))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Zählen. Es müssen genau 6 Quadrate sein.")
        t1 = Text("✓ 6 Quadrate", font_size=30, color=GRUEN).move_to(V(X, 1.8))
        self.play(FadeIn(t1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Gegenüberliegende Flächen haben hier die gleiche Farbe. Sie berühren sich nie.")
        self.play(*[q.animate.set_fill(f, 0.6) for q, f in zip(n1, farben)])
        t2 = Text("✓ Gegenüber: nie Nachbarn", font_size=28, color=GRUEN).move_to(V(X, 1.1))
        self.play(FadeIn(t2))
        self.pause(2.5)

        # 4
        falsch = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)]
        n2 = netz(falsch, -5.6, -0.85, [GRAU] * 6)
        self.schritt("Schritt 3: Dieses Netz geht nicht. Es hat einen 2×2-Block – dort würden Flächen übereinander liegen.")
        self.play(FadeIn(n2))
        block = SurroundingRectangle(VGroup(n2[0], n2[1], n2[2], n2[3]), color=ROT, buff=0.05, stroke_width=6)
        self.play(Create(block))
        t3 = Text("✗ kein 2×2-Block!", font_size=30, color=ROT).move_to(V(X, 0.45))
        self.play(FadeIn(t3))
        self.pause(2.5)

        # 5
        self.schritt("So korrigieren wir: Das Quadrat oben links wandert nach unten. Jetzt ist es ein Würfelnetz.")
        self.play(FadeOut(block), n2[0].animate.move_to(V(-5.6 + 1 * S, -0.85 - 2 * S)), run_time=1.5)
        self.play(n2.animate.set_fill(GRUEN, 0.5))
        self.pause(2.0)

        # 6
        m = Text("6 Quadrate,\nkein 2×2-Block,\nhöchstens 4 in einer Reihe,\nkeine Fläche doppelt", font_size=26).move_to(V(X, -1.45))
        self.schritt("Merke: 6 Quadrate, kein 2×2-Block, höchstens 4 in einer Reihe, keine Fläche doppelt.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
