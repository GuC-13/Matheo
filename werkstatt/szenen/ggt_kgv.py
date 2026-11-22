from matheo_stil import *

META = {
    "id": "ggt-kgv",
    "titel": "ggT und kgV – gemeinsame Teiler und Vielfache",
    "lernziele": ["M1K2-2c-3"],
    "uebungen": ["2c-ggt", "2c-kgv", "2c-sachaufgabe"],
    "kernidee": "ggT: alle Teiler beider Zahlen aufschreiben, die grösste gemeinsame Zahl nehmen. "
                "kgV: Vielfache beider Zahlen aufschreiben, die kleinste gemeinsame Zahl nehmen.",
    "merksatz": "ggT(12, 18) = 6 · kgV(12, 18) = 36",
}

GOLD = "#C2850C"


def reihe(zahlen, y, x0, markiert, farbe):
    g = VGroup()
    for i, n in enumerate(zahlen):
        g.add(formel(str(n), 40, color=farbe if n in markiert else TINTE).move_to(V(x0 + 0.95 * i, y)))
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Gemeinsam teilen, gemeinsam treffen")
        X0 = -3.2
        l1 = formel(r"T(12):", 40).move_to(V(-5.3, 2.0))
        l2 = formel(r"T(18):", 40).move_to(V(-5.3, 1.3))
        t12 = reihe([1, 2, 3, 4, 6, 12], 2.0, X0, {1, 2, 3, 6}, BLAU)
        t18 = reihe([1, 2, 3, 6, 9, 18], 1.3, X0, {1, 2, 3, 6}, BLAU)

        # 1
        self.schritt("Zahlen 12 und 18. Schritt 1: Alle Teiler von beiden aufschreiben.")
        self.play(Write(l1), Write(t12))
        self.play(Write(l2), Write(t18))
        for g in (t12, t18):
            for m in g:
                m.set_color(TINTE)
        self.pause(2.5)

        # 2
        ggt = formel(r"\text{ggT}(12, 18) = 6", 46, color=BLAU).move_to(V(4.2, 1.65))
        self.schritt("Gemeinsame Teiler: 1, 2, 3 und 6. Der grösste ist 6. Das ist der ggT.")
        self.play(*[m.animate.set_color(BLAU) for g in (t12, t18) for m in g if m.get_tex_string() in ("1", "2", "3", "6")])
        self.play(Indicate(t12[4], color=BLAU), Indicate(t18[3], color=BLAU))
        self.play(Write(ggt))
        self.pause(2.5)

        # 3
        v1 = formel(r"V(12):", 40).move_to(V(-5.3, -0.3))
        v2 = formel(r"V(18):", 40).move_to(V(-5.3, -1.0))
        w12 = reihe([12, 24, 36, 48, 60], -0.3, X0, set(), ROT)
        w18 = reihe([18, 36, 54, 72], -1.0, X0, set(), ROT)
        for g in (w12, w18):
            for i, m in enumerate(g):
                m.move_to(V(X0 + 1.15 * i, m.get_center()[1]))
        self.schritt("Schritt 2: Jetzt die Vielfachen aufschreiben: 12, 24, 36 … und 18, 36, 54 …")
        self.play(Write(v1), Write(w12))
        self.play(Write(v2), Write(w18))
        self.pause(2.5)

        # 4
        kgv = formel(r"\text{kgV}(12, 18) = 36", 46, color=ROT).move_to(V(4.2, -0.65))
        self.schritt("Die kleinste Zahl, die in beiden Reihen vorkommt, ist 36. Das ist das kgV.")
        self.play(w12[2].animate.set_color(ROT), w18[1].animate.set_color(ROT))
        self.play(Write(kgv))
        self.pause(2.5)

        # 5
        bus = formel(r"\text{Busse alle 12 und 18 Min.} \to \text{nach 36 Min. zusammen}", 34, color=GOLD).move_to(V(0, -2.1))
        self.schritt("Zwei Busse fahren alle 12 und alle 18 Minuten ab. Nach 36 Minuten wieder zusammen.")
        self.play(Write(bus))
        self.pause(3.0)

        # 6
        self.schritt("Merke: ggT = grösster gemeinsamer Teiler. kgV = kleinstes gemeinsames Vielfaches.")
        self.merksatz(VGroup(ggt, kgv))
        self.pause(3.5)
