from matheo_stil import *

META = {
    "id": "ms-kmh",
    "titel": "m/s und km/h umrechnen – mal oder durch 3,6",
    "lernziele": ["M2K9-9a-2"],
    "uebungen": ["m2-9a-einheit", "m2-9a-v"],
    "kernidee": "1 m pro Sekunde sind in einer Stunde (3600 s) 3600 m = 3,6 km. Darum: m/s mal 3,6 gibt km/h, "
                "km/h durch 3,6 gibt m/s.",
    "merksatz": "m/s · 3,6 = km/h.  km/h : 3,6 = m/s.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("m/s und km/h")
        X = 3.2

        # 1
        self.schritt("Ein Velo fährt 1 Meter pro Sekunde. Wie viele km/h sind das?")
        f0 = formel(r"1\,\tfrac{\text{m}}{\text{s}} = \;?\,\tfrac{\text{km}}{\text{h}}", 52).move_to(V(-3.0, 2.0))
        self.play(Write(f0))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: 1 Stunde hat 3600 Sekunden. Das Velo fährt also 3600 m.")
        f1 = formel(r"1 \text{ h} = 3600 \text{ s} \;\Rightarrow\; 3600 \text{ m}", 44).move_to(V(-2.6, 0.9))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: 3600 m sind 3,6 km. Also: 1 m/s = 3,6 km/h.")
        f2 = formel(r"1\,\tfrac{\text{m}}{\text{s}} = 3{,}6\,\tfrac{\text{km}}{\text{h}}", 52, color=BLAU).move_to(V(-3.0, -0.2))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Sprinter: 10 m/s = 36 km/h. Auto: 72 km/h = 20 m/s.")
        g1 = formel(r"10 \cdot 3{,}6 = 36 \;\tfrac{\text{km}}{\text{h}}", 42, color=GRUEN).move_to(V(X, 1.8))
        g2 = formel(r"72 : 3{,}6 = 20 \;\tfrac{\text{m}}{\text{s}}", 42, color=ROT).move_to(V(X, 0.8))
        self.play(Write(g1))
        self.play(Write(g2))
        self.pause(2.5)

        # 5
        pf = VGroup(Text("m/s", font_size=32), Text("km/h", font_size=32)).arrange(RIGHT, buff=2.4).move_to(V(X, -1.0))
        a1 = CurvedArrow(pf[0].get_top() + UP * 0.1, pf[1].get_top() + UP * 0.1, angle=-PI / 3, color=GRUEN)
        a2 = CurvedArrow(pf[1].get_bottom() + DOWN * 0.1, pf[0].get_bottom() + DOWN * 0.1, angle=-PI / 3, color=ROT)
        l1 = Text("· 3,6", font_size=26, color=GRUEN).next_to(a1, UP, 0.05)
        l2 = Text(": 3,6", font_size=26, color=ROT).next_to(a2, DOWN, 0.05)
        self.schritt("Merke: Von m/s zu km/h mal 3,6. Zurück durch 3,6.")
        self.play(FadeIn(pf), Create(a1), Create(a2), FadeIn(l1), FadeIn(l2))
        self.merksatz(VGroup(pf, a1, a2, l1, l2), GRUEN)
        self.pause(3.5)
