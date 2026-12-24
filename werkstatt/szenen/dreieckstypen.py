from matheo_stil import *

META = {
    "id": "dreieckstypen",
    "titel": "Die sieben Dreiecktypen – nach Seiten und nach Winkeln",
    "lernziele": ["M1K7-7c-2"],
    "uebungen": ["7c-art"],
    "kernidee": "Nach den Seiten: ungleichseitig, gleichschenklig, gleichseitig. Nach dem grössten Winkel: spitz-, "
                "recht- oder stumpfwinklig. Kombiniert gibt es 7 Typen – ein gleichseitiges Dreieck ist immer spitzwinklig.",
    "merksatz": "Jedes Dreieck hat zwei Namen: einen für die Seiten, einen für den grössten Winkel.",
}

SP = ["ungleichseitig", "gleichschenklig", "gleichseitig"]
ZE = ["spitzwinklig", "rechtwinklig", "stumpfwinklig"]
XS = [-1.4, 1.6, 4.6]
YS = [1.35, 0.15, -1.1]
FORMEN = {
    (0, 0): [V(-0.7, -0.4), V(0.75, -0.4), V(0.15, 0.5)],
    (0, 1): [V(-0.7, 0.0), V(0.0, -0.4), V(-0.7, 0.5)],
    (0, 2): [V(-0.9, -0.35), V(0.9, -0.35), V(-0.45, 0.25)],
}
FORMEN[(0, 1)] = [V(-0.6, -0.4), V(0.8, -0.4), V(-0.6, 0.45)]
FORMEN[(1, 0)] = [V(-0.45, -0.4), V(0.45, -0.4), V(0, 0.5)]
FORMEN[(1, 1)] = [V(-0.5, -0.4), V(0.5, -0.4), V(-0.5, 0.6)]
FORMEN[(1, 1)] = [V(-0.6, -0.4), V(0.6, -0.4), V(0, 0.2)]
FORMEN[(1, 2)] = [V(-0.9, -0.3), V(0.9, -0.3), V(0, 0.15)]
FORMEN[(2, 0)] = [V(-0.5, -0.38), V(0.5, -0.38), V(0, 0.487)]
FORMEN[(1, 1)] = [V(-0.55, -0.35), V(0.55, -0.35), V(0, 0.2)]
FORMEN[(1, 1)] = [V(-0.7, -0.35), V(0.7, -0.35), V(0, 0.35)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die sieben Dreiecktypen")
        kopf = VGroup(*[Text(t, font_size=22, color=BLAU).move_to(V(x, 2.25)) for t, x in zip(SP, XS)])
        seite = VGroup(*[Text(t, font_size=22, color=ROT).move_to(V(-4.6, y)) for t, y in zip(ZE, YS)])
        linien = VGroup(Line(V(-5.9, 1.95), V(6.0, 1.95), color=GRAU, stroke_width=2),
                        Line(V(-3.2, 2.5), V(-3.2, -1.75), color=GRAU, stroke_width=2))

        # 1
        self.schritt("Dreiecke bekommen zwei Namen. Oben stehen die Namen für die Seiten.")
        self.play(Create(linien), FadeIn(kopf))
        self.pause(2.0)

        # 2
        self.schritt("Links stehen die Namen für den grössten Winkel: spitz, recht oder stumpf.")
        self.play(FadeIn(seite))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 1: Ungleichseitige Dreiecke gibt es in allen drei Winkel-Arten.")
        def zeig(s, z, farbe):
            pts = [V(XS[s], YS[z]) + p for p in FORMEN[(s, z)]]
            return Polygon(*pts, color=TINTE, stroke_width=3, fill_color=farbe, fill_opacity=0.5)
        for z in range(3):
            self.play(FadeIn(zeig(0, z, GELB)), run_time=0.6)
        self.pause(1.5)

        # 4
        self.schritt("Schritt 2: Gleichschenklige auch – zwei Seiten sind gleich lang.")
        for z in range(3):
            self.play(FadeIn(zeig(1, z, GRUEN)), run_time=0.6)
        self.pause(1.5)

        # 5
        self.schritt("Schritt 3: Gleichseitige haben drei 60°-Winkel. Sie sind immer spitzwinklig.")
        self.play(FadeIn(zeig(2, 0, VIOLETT)))
        kr = VGroup(*[Cross(scale_factor=0.3, stroke_color=ROT, stroke_width=6).move_to(V(XS[2], YS[z])) for z in (1, 2)])
        self.play(Create(kr))
        self.pause(2.0)

        # 6
        m = Text("3 + 3 + 1 = 7 Typen", font_size=30).move_to(V(XS[2], -2.55))
        m = Text("Zwei Namen: Seiten + grösster Winkel → 7 Typen", font_size=28).move_to(V(0.5, -2.55))
        self.schritt("Merke: Jedes Dreieck hat zwei Namen. So gibt es genau 7 Dreiecktypen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
