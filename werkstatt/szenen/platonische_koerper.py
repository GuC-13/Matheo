from matheo_stil import *

META = {
    "id": "platonische-koerper-fuenf",
    "titel": "Warum gibt es nur fünf platonische Körper?",
    "lernziele": ["M3K5-5b-1"],
    "uebungen": ["m3-5c-eckenwinkel", "m3-5b-faces"],
    "kernidee": "An jeder Ecke treffen mindestens 3 gleiche regelmässige Vielecke zusammen, und ihre Winkel müssen zusammen "
                "weniger als 360° ergeben – sonst liegt alles flach. Das klappt nur fünfmal.",
    "merksatz": "Winkel an einer Ecke zusammen < 360°: 3, 4, 5 Dreiecke · 3 Quadrate · 3 Fünfecke → 5 Körper.",
}

GOLD = "#C2850C"
FARBE = {3: ROT, 4: BLAU, 5: GRUEN, 6: VIOLETT}


def ecke(n, k, z, s):
    """k regelmässige n-Ecke (Seite s) mit einer Ecke im Punkt z, nebeneinander gelegt."""
    a = (n - 2) * PI / n
    g = VGroup()
    start = PI / 2 - k * a / 2
    for i in range(k):
        th = start + i * a
        pts, p, d = [z], np.array(z, dtype=float), th
        for _ in range(n - 1):
            p = p + s * V(np.cos(d), np.sin(d))
            pts.append(p)
            d += TAU / n
        g.add(Polygon(*pts, color=TINTE, stroke_width=2.5, fill_color=FARBE[n], fill_opacity=0.5))
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Nur fünf platonische Körper")
        XS = [-5.0, -1.7, 1.7, 5.0]
        YZ = 0.6

        def reihe(daten, ab=0):
            g = VGroup()
            for x, (n, k, s, tex, name, ok) in zip(XS[ab:], daten):
                z = V(x, YZ)
                bild = ecke(n, k, z, s)
                rech = formel(tex, 32, color=GRUEN if ok else ROT).move_to(V(x, -1.25))
                nam = Text(name, font_size=24, color=TINTE if ok else ROT).move_to(V(x, -1.85))
                g.add(VGroup(bild, rech, nam))
            return g

        # 1
        self.schritt("Platonische Körper: alle Flächen gleich und regelmässig, an jeder Ecke gleich viele.")
        eins = reihe([(3, 3, 1.1, r"3 \cdot 60^\circ = 180^\circ", "Tetraeder", True)])
        self.play(FadeIn(eins[0][0]))
        self.pause(2.5)

        # 2
        self.schritt("An einer Ecke treffen mindestens 3 Flächen zusammen. Es muss eine Lücke bleiben.")
        luecke = Arc(0.55, PI / 2 + 1.5 * PI / 3 * 1, TAU - PI, arc_center=V(XS[0], YZ), color=GOLD, stroke_width=5)
        self.play(Create(luecke))
        self.play(Write(eins[0][1]), FadeIn(eins[0][2]))
        self.pause(2.5)

        # 3 – Dreiecke
        r1 = reihe([(3, 4, 1.1, r"4 \cdot 60^\circ = 240^\circ", "Oktaeder", True),
                    (3, 5, 1.1, r"5 \cdot 60^\circ = 300^\circ", "Ikosaeder", True),
                    (3, 6, 1.1, r"6 \cdot 60^\circ = 360^\circ", "flach!", False)], ab=1)
        self.schritt("Dreiecke haben 60°. 3, 4 oder 5 an einer Ecke gehen. Bei 6 ist es 360° – flach.")
        self.play(LaggedStart(*[FadeIn(g) for g in r1], lag_ratio=0.4), run_time=2.5)
        self.pause(2.5)

        # 4 – Quadrate
        self.schritt("Quadrate haben 90°. 3 Quadrate geben 270° – das ist der Würfel. 4 sind schon flach.")
        self.play(FadeOut(eins), FadeOut(luecke), FadeOut(r1))
        r2 = reihe([(4, 3, 1.0, r"3 \cdot 90^\circ = 270^\circ", "Würfel", True),
                    (4, 4, 1.0, r"4 \cdot 90^\circ = 360^\circ", "flach!", False)])
        self.play(LaggedStart(*[FadeIn(g) for g in r2], lag_ratio=0.4), run_time=1.8)
        self.pause(2.5)

        # 5 – Fünf- und Sechsecke
        r3 = reihe([(5, 3, 0.8, r"3 \cdot 108^\circ = 324^\circ", "Dodekaeder", True),
                    (6, 3, 0.75, r"3 \cdot 120^\circ = 360^\circ", "flach!", False)], ab=2)
        self.schritt("Fünfecke haben 108°: 3 davon geben 324° – geht. Sechsecke: 3 · 120° = 360° – flach.")
        self.play(LaggedStart(*[FadeIn(g) for g in r3], lag_ratio=0.4), run_time=1.8)
        self.pause(2.5)

        # 6
        self.schritt("Merke: Zusammen weniger als 360° – das klappt nur 5-mal. Darum gibt es 5 platonische Körper.")
        self.play(FadeOut(r2), FadeOut(r3))
        namen = ["Tetraeder", "Oktaeder", "Ikosaeder", "Würfel", "Dodekaeder"]
        liste_ = VGroup(*[Text(f"{i + 1}. {n}", font_size=32) for i, n in enumerate(namen)]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(V(0, 0.2))
        self.play(LaggedStart(*[FadeIn(t) for t in liste_], lag_ratio=0.2))
        self.merksatz(liste_)
        self.pause(3.5)
