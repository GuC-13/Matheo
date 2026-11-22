from matheo_stil import *

META = {
    "id": "potenz-negative-hochzahl",
    "titel": "Negative Hochzahlen – das Muster geht weiter",
    "lernziele": ["M3K3-3a-5"],
    "uebungen": ["m3-3a-negexp", "m3-3a-negexp-mc"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Wird die Hochzahl um 1 kleiner, wird der Wert durch die Basis geteilt. Setzt man dieses Muster fort, "
                "folgen 10⁰ = 1 und 10⁻¹ = 1/10: Die negative Hochzahl bedeutet «eins durch».",
    "merksatz": "a⁻ⁿ = 1 / aⁿ und a⁰ = 1.",
}

ZEILEN = [("10^{3}", "1000"), ("10^{2}", "100"), ("10^{1}", "10"), ("10^{0}", "1"),
          ("10^{-1}", r"\frac{1}{10}"), ("10^{-2}", r"\frac{1}{100}")]
YS = [2.35, 1.5, 0.65, -0.2, -1.1, -2.15]
XP, XG, XW = -5.2, -4.1, -3.6


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Negative Hochzahlen")
        X = 3.6
        pot = [formel(p, 46).move_to(V(XP, y)) for (p, _), y in zip(ZEILEN, YS)]
        gl = [formel("=", 46).move_to(V(XG, y)) for y in YS]
        wert = [formel(w, 46 if i < 4 else 40).move_to(V(XW, y), aligned_edge=LEFT) for i, ((_, w), y) in enumerate(zip(ZEILEN, YS))]

        def pfeil(i):
            b = ArcBetweenPoints(V(-1.6, YS[i] - 0.1), V(-1.6, YS[i + 1] + 0.1), angle=-PI / 2, color=ROT, stroke_width=4)
            b.add_tip(tip_length=0.18, tip_width=0.18)
            return VGroup(b, formel(": 10", 32, color=ROT).next_to(b, RIGHT, buff=0.1))

        # 1 — bekannte Potenzen
        self.schritt("Zehnerpotenzen der Reihe nach: 10³ = 1000, 10² = 100, 10¹ = 10.")
        for i in range(3):
            self.play(Write(pot[i]), FadeIn(gl[i]), Write(wert[i]), run_time=0.9)
        self.pause(2.5)

        # 2 — Muster
        pf = [pfeil(i) for i in range(5)]
        self.schritt("Von Zeile zu Zeile wird die Hochzahl um 1 kleiner – und der Wert durch 10 geteilt.")
        self.play(Create(pf[0][0]), FadeIn(pf[0][1]))
        self.play(Create(pf[1][0]), FadeIn(pf[1][1]))
        self.pause(3)

        # 3 — hoch null
        self.schritt("Das Muster geht weiter: Hochzahl 0, und 10 : 10 = 1. Also ist 10⁰ = 1.")
        self.play(Create(pf[2][0]), FadeIn(pf[2][1]))
        self.play(Write(pot[3]), FadeIn(gl[3]), Write(wert[3]))
        self.pause(3)

        # 4 — hoch minus eins
        self.schritt("Noch ein Schritt: Hochzahl −1, und 1 : 10 = 1/10. Also ist 10⁻¹ = 1/10.")
        self.play(Create(pf[3][0]), FadeIn(pf[3][1]))
        self.play(Write(pot[4]), FadeIn(gl[4]), Write(wert[4]))
        self.pause(3)

        # 5 — hoch minus zwei
        e2 = formel(r"10^{-2} = \frac{1}{100} = \frac{1}{10^2}", 46).move_to(V(X, 1.9))
        self.schritt("Und 10⁻² = 1/100 = 1/10². Die negative Hochzahl schickt die Potenz in den Nenner.")
        self.play(Create(pf[4][0]), FadeIn(pf[4][1]))
        self.play(Write(pot[5]), FadeIn(gl[5]), Write(wert[5]))
        self.play(Write(e2))
        self.pause(3)

        # 6 — Merksatz
        merk = formel(r"a^{-n} = \frac{1}{a^n} \qquad a^0 = 1", 50).move_to(V(X, 0.1))
        bsp = formel(r"2^{-3} = \frac{1}{2^3} = \frac{1}{8}", 44).move_to(V(X, -1.75))
        self.schritt("Das gilt für jede Basis: a⁻ⁿ = 1 durch aⁿ. Zum Beispiel 2⁻³ = 1/8.")
        self.play(Write(merk))
        self.merksatz(merk)
        self.play(Write(bsp))
        self.pause(3.5)
