from matheo_stil import *

META = {
    "id": "dritte-potenz-wurzel",
    "titel": "Dritte Potenz und dritte Wurzel beim Würfel",
    "lernziele": ["M3K3-3a-1", "M3K3-3a-2"],
    "uebungen": ["m3-3a-kubik", "m3-5d-formel"],
    "kernidee": "Das Volumen eines Würfels ist a · a · a = a³. Kennt man das Volumen, findet man die Kante mit der dritten "
                "Wurzel: a = ∛V. Die dritte Wurzel macht die dritte Potenz rückgängig.",
    "merksatz": "V = a³ und a = ∛V. Die dritte Wurzel macht hoch 3 rückgängig.",
}


def wuerfel(o, a, farbe):
    K = 0.62
    def P(x, y, z):
        return o + V(K * (x + 0.5 * y), K * (z + 0.4 * y))
    vorne = Polygon(P(0, 0, 0), P(a, 0, 0), P(a, 0, a), P(0, 0, a), color=farbe, fill_color=farbe, fill_opacity=0.35, stroke_width=3)
    oben = Polygon(P(0, 0, a), P(a, 0, a), P(a, a, a), P(0, a, a), color=farbe, fill_color=farbe, fill_opacity=0.2, stroke_width=3)
    rechts = Polygon(P(a, 0, 0), P(a, a, 0), P(a, a, a), P(a, 0, a), color=farbe, fill_color=farbe, fill_opacity=0.5, stroke_width=3)
    return VGroup(vorne, oben, rechts)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Dritte Potenz und dritte Wurzel")
        X = 3.3

        # 1
        self.schritt("Ein Würfel hat die Kante 3 cm. Wie gross ist sein Volumen?")
        w = wuerfel(V(-6.0, -1.8), 3, BLAU)
        self.play(FadeIn(w))
        self.play(FadeIn(Text("3 cm", font_size=26, color=BLAU).next_to(w[0], DOWN, 0.15)))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Länge mal Breite mal Höhe: 3 · 3 · 3 = 3³ = 27 cm³.")
        f1 = formel(r"V = a^3 = 3 \cdot 3 \cdot 3 = 27 \text{ cm}^3", 44, color=BLAU).move_to(V(X - 0.6, 1.9))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Rückwärts: Ein Würfel hat 64 cm³. Welche Zahl hoch 3 gibt 64?")
        f2 = formel(r"a^3 = 64", 46).move_to(V(X - 0.6, 0.9))
        self.play(Write(f2))
        self.pause(1.5)

        # 3b
        self.schritt("Schritt 3: Die dritte Wurzel: 4 · 4 · 4 = 64, also a = 4 cm.")
        f3 = formel(r"a = \sqrt[3]{64} = 4 \text{ cm}", 46, color=GRUEN).move_to(V(X - 0.6, -0.1))
        self.play(Write(f3))
        self.pause(2.0)

        # 4
        self.schritt("Auch Formeln mit hoch 3 löst man so auf: zuerst a³ allein, dann dritte Wurzel.")
        f4 = formel(r"2a^3 = 250 \;\Rightarrow\; a^3 = 125 \;\Rightarrow\; a = 5", 38, color=VIOLETT).move_to(V(X - 0.6, -1.0))
        self.play(Write(f4))
        self.pause(2.5)

        # 5
        m = Text("V = a³   ↔   a = ∛V", font_size=30).move_to(V(X - 0.6, -2.1))
        self.schritt("Merke: Die dritte Wurzel macht hoch 3 rückgängig.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
