from matheo_stil import *

META = {
    "id": "bauplan-wuerfelkoerper",
    "titel": "Würfelkörper und Bauplan – Würfel richtig zählen",
    "lernziele": ["M1K4-4b-1", "M1K9-9a-2"],
    "uebungen": ["9b-vol", "4a-faces"],
    "kernidee": "Ein Bauplan zeigt den Würfelkörper von oben. Die Zahl in jedem Feld sagt, wie viele Würfel dort "
                "übereinander stehen. Die Summe aller Zahlen ist die Anzahl Würfel – auch die versteckten.",
    "merksatz": "Bauplan: Zahl = Würfel übereinander. Alle Zahlen addieren.",
}

PLAN = {(0, 0): 3, (1, 0): 1, (0, 1): 2, (1, 1): 1, (2, 0): 1}   # (Spalte, Tiefe): Höhe
K = 0.8


def P(x, y, z, o):
    return o + V(K * (x + 0.5 * y), K * (z + 0.4 * y))


def wuerfel(x, y, z, o, farbe):
    a = [P(x, y, z, o), P(x + 1, y, z, o), P(x + 1, y, z + 1, o), P(x, y, z + 1, o)]
    t = [P(x, y, z + 1, o), P(x + 1, y, z + 1, o), P(x + 1, y + 1, z + 1, o), P(x, y + 1, z + 1, o)]
    r = [P(x + 1, y, z, o), P(x + 1, y + 1, z, o), P(x + 1, y + 1, z + 1, o), P(x + 1, y, z + 1, o)]
    kw = dict(color=TINTE, stroke_width=2.5)
    return VGroup(Polygon(*a, fill_color=farbe, fill_opacity=1, **kw),
                  Polygon(*t, fill_color=interpolate_color(ManimColor(farbe), WHITE, 0.45), fill_opacity=1, **kw),
                  Polygon(*r, fill_color=interpolate_color(ManimColor(farbe), BLACK, 0.2), fill_opacity=1, **kw))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Würfel zählen mit dem Bauplan")
        o = V(-5.6, -1.9)
        reihen = []
        for (x, y), h in sorted(PLAN.items(), key=lambda e: (-e[0][1], e[0][0])):
            for z in range(h):
                reihen.append(wuerfel(x, y, z, o, BLAU))

        # 1
        self.schritt("Wie viele Würfel sind das? Einige sind von vorne gar nicht zu sehen!")
        self.play(LaggedStart(*[FadeIn(w) for w in reihen], lag_ratio=0.1))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Wir schauen von oben. Jedes Feld zeigt eine Säule.")
        x0, y0 = 1.2, 0.4
        felder = VGroup()
        zahlen = VGroup()
        for (x, y), h in PLAN.items():
            q = Square(0.9, color=TINTE, stroke_width=3, fill_color=GELB, fill_opacity=0.3).move_to(V(x0 + 0.9 * x, y0 + 0.9 * y))
            felder.add(q)
            zahlen.add(Text(str(h), font_size=34).move_to(q))
        self.play(FadeIn(felder))
        self.play(FadeIn(Text("von oben", font_size=24).move_to(V(x0 + 0.9, y0 + 2.0))))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: In jedes Feld schreiben wir, wie viele Würfel dort übereinander stehen.")
        self.play(LaggedStart(*[Write(z) for z in zahlen], lag_ratio=0.3))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 3: Alle Zahlen zusammenzählen. Das sind alle Würfel, auch die versteckten.")
        f = formel(r"3 + 1 + 1 + 2 + 1 = 8", 46).move_to(V(2.2, -1.2))
        self.play(Write(f))
        self.pause(2.5)

        # 5
        m = Text("Bauplan: Zahl = Würfel übereinander.\nAlle Zahlen addieren.", font_size=26).move_to(V(2.6, -2.25))
        self.schritt("Merke: Im Bauplan steht, wie viele Würfel übereinander stehen. Alle Zahlen addieren.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
