from matheo_stil import *

META = {
    "id": "ecken-kanten-flaechen-euler",
    "titel": "Ecken, Kanten, Flächen – und der Trick von Euler",
    "lernziele": ["M1K4-4a-1", "M1K4-4a-5"],
    "uebungen": ["4a-faces", "4a-edges", "4a-vertices", "4a-euler"],
    "kernidee": "Flächen sind die ebenen Seiten, Kanten die Linien dazwischen, Ecken die Spitzen. "
                "Bei allen solchen Körpern gilt: Ecken + Flächen − Kanten = 2.",
    "merksatz": "Ecken + Flächen − Kanten = 2 (Polyedersatz von Euler)",
}

A = 2.6
DT = np.array([1.2, 0.85, 0])
O = V(-6.0, -2.2)
OCKER = "#C2850C"          # dunkleres Gelb für Schrift


def p(x, y, z):
    return O + V(x * A, z * A) + DT * y


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ecken, Kanten und Flächen")
        X = 3.0
        ecken = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        kanten = [(a, b) for i, a in enumerate(ecken) for b in ecken[i + 1:] if sum(u != v for u, v in zip(a, b)) == 1]
        versteckt = lambda e: e == (0, 1, 0)
        linien = VGroup()
        for a, b in kanten:
            if versteckt(a) or versteckt(b):
                linien.add(DashedLine(p(*a), p(*b), color=GRAU, stroke_width=3))
            else:
                linien.add(Line(p(*a), p(*b), color=TINTE, stroke_width=4))

        def seite(achse, wert):
            pts = [e for e in ecken if e[achse] == wert]
            pts = sorted(pts, key=lambda e: np.arctan2(*(p(*e) - np.mean([p(*q) for q in pts], axis=0))[1::-1]))
            return Polygon(*[p(*e) for e in pts], stroke_width=0, fill_color=GELB, fill_opacity=0.0)

        flaechen = [seite(1, 0), seite(2, 1), seite(0, 1), seite(1, 1), seite(2, 0), seite(0, 0)]

        # 1
        self.schritt("Ein Würfel hat Flächen, Kanten und Ecken. Wir zählen alles der Reihe nach.")
        self.add(*flaechen)
        self.play(Create(linien), run_time=1.5)
        self.pause(2.0)

        def zeile(text, n, y, farbe):
            t = Text(text, font_size=30, color=farbe).move_to(V(X - 1.0, y), aligned_edge=LEFT)
            z = formel(str(n), 44, color=farbe).move_to(V(X + 2.6, y))
            return t, z

        # 2 – Flächen
        tf, zf = zeile("Flächen", 6, 2.0, OCKER)
        self.schritt("Flächen sind die flachen Seiten. Vorne, oben, rechts – und hinten, unten, links: 6.")
        self.play(FadeIn(tf))
        zahl = formel("0", 44, color=OCKER).move_to(zf)
        self.add(zahl)
        for i, f in enumerate(flaechen):
            neu = formel(str(i + 1), 44, color=OCKER).move_to(zf)
            self.play(f.animate.set_fill(GELB, 0.5 if i < 3 else 0.35), Transform(zahl, neu), run_time=0.5)
            if i >= 3:
                self.play(f.animate.set_fill(GELB, 0.15), run_time=0.3)
        self.pause(2.0)

        # 3 – Kanten
        tk, zk = zeile("Kanten", 12, 1.1, ROT)
        self.schritt("Kanten sind die Linien, wo zwei Flächen zusammenstossen. Es sind 12.")
        self.play(FadeIn(tk))
        zahl2 = formel("0", 44, color=ROT).move_to(zk)
        self.add(zahl2)
        for i, l in enumerate(linien):
            self.play(l.animate.set_color(ROT), Transform(zahl2, formel(str(i + 1), 44, color=ROT).move_to(zk)), run_time=0.25)
        self.pause(2.0)

        # 4 – Ecken
        te, ze = zeile("Ecken", 8, 0.2, BLAU)
        self.schritt("Ecken sind die Spitzen, wo Kanten zusammenkommen. Es sind 8.")
        self.play(FadeIn(te))
        zahl3 = formel("0", 44, color=BLAU).move_to(ze)
        self.add(zahl3)
        for i, e in enumerate(ecken):
            self.play(FadeIn(Dot(p(*e), radius=0.11, color=BLAU), scale=2), Transform(zahl3, formel(str(i + 1), 44, color=BLAU).move_to(ze)), run_time=0.3)
        self.pause(2.0)

        # 5 – Euler
        eu = formel(r"8 + 6 - 12 = 2", 50).move_to(V(X + 0.6, -1.0))
        self.schritt("Eulers Trick: Ecken plus Flächen minus Kanten. 8 + 6 − 12 = 2.")
        self.play(Write(eu))
        self.pause(2.5)

        # 6 – Pyramide
        py = formel(r"\text{Pyramide: } 5 + 5 - 8 = 2", 40).move_to(V(X + 0.6, -2.0))
        self.schritt("Das klappt bei jedem solchen Körper. Pyramide: 5 Ecken, 5 Flächen, 8 Kanten → 2.")
        self.play(Write(py))
        self.merksatz(eu)
        self.pause(3.5)
