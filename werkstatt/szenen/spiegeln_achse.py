from matheo_stil import *

META = {
    "id": "spiegeln-an-der-achse",
    "titel": "Eine Figur an einer Achse spiegeln",
    "lernziele": ["M1K1-1c-1", "M1K1-1a-3"],
    "uebungen": ["1c-bildpunkt", "1c-bildpunkt-tippen", "1c-x", "1c-y"],
    "kernidee": "Jeder Bildpunkt liegt genau gegenüber: senkrecht zur Achse und gleich weit weg wie der Originalpunkt. "
                "Man spiegelt Punkt für Punkt und verbindet am Schluss.",
    "merksatz": "Senkrecht zur Achse gehen, Häuschen zählen, auf der anderen Seite gleich weit weitergehen.",
}

ACHSE = -3.0
A, B, C = V(-5.0, 1.5), V(-4.0, -1.5), V(-3.5, 0.5)
gespiegelt = lambda p: V(2 * ACHSE - p[0], p[1])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Spiegeln an einer Achse")
        papier = raster(-6.5, -2.5, 0.5, 2.5)
        achse = DashedLine(V(ACHSE, -2.6), V(ACHSE, 2.7), color=BLAU, stroke_width=5, dash_length=0.15)
        s_lbl = Text("Achse", font_size=22, color=BLAU).move_to(V(ACHSE + 0.55, 2.55))
        fig = Polygon(A, B, C, color=TINTE, stroke_width=4, fill_color=GELB, fill_opacity=0.6)
        namen = VGroup(*[Text(n, font_size=24).move_to(p + d) for n, p, d in
                         (("A", A, V(-0.3, 0.25)), ("B", B, V(-0.3, -0.2)), ("C", C, V(0.05, 0.35)))])
        so = liste(["So geht's:", "1. Senkrecht zur Achse gehen", "2. Häuschen zählen",
                    "3. Gleich weit weitergehen", "4. Bildpunkte verbinden"], 1.3, 2.0, 26, 0.62)
        so[0].set_color(BLAU).shift(UP * 0.25)

        # 1
        self.schritt("Die Achse ist wie ein Spiegel. Das Bild liegt genau gegenüber.")
        self.play(Create(papier), run_time=1.0)
        self.play(Create(achse), FadeIn(s_lbl))
        self.play(DrawBorderThenFill(fig), FadeIn(namen))
        self.play(FadeIn(so[0]))
        self.pause(2.0)

        # 2 – A senkrecht zur Achse, zählen
        self.schritt("Von A gerade zur Achse gehen, im rechten Winkel. Häuschen zählen: 4.")
        self.play(FadeIn(so[1]), FadeIn(so[2]))
        hin = Line(A, V(ACHSE, A[1]), color=ROT, stroke_width=5)
        self.play(Create(hin), run_time=1.2)
        rw = rechter_winkel(V(ACHSE, A[1]), A, V(ACHSE, -2.5), 0.25, ROT)
        zahlen = VGroup(*[formel(str(i + 1), 26, color=ROT).move_to(V(-4.75 + 0.5 * i, A[1] + 0.3)) for i in range(4)])
        self.play(Create(rw))
        self.play(LaggedStart(*[FadeIn(z) for z in zahlen], lag_ratio=0.4), run_time=1.6)
        self.pause(2.0)

        # 3 – gleich weit weiter
        self.schritt("Auf der anderen Seite gleich weit weitergehen: wieder 4 Häuschen. Dort ist A'.")
        self.play(FadeIn(so[3]))
        weiter = Line(V(ACHSE, A[1]), gespiegelt(A), color=ROT, stroke_width=5)
        zahlen2 = VGroup(*[formel(str(i + 1), 26, color=ROT).move_to(V(-2.75 + 0.5 * i, A[1] + 0.3)) for i in range(4)])
        self.play(Create(weiter), LaggedStart(*[FadeIn(z) for z in zahlen2], lag_ratio=0.4), run_time=1.6)
        a2 = punkt(gespiegelt(A), ROT, 0.09)
        a2l = Text("A'", font_size=24, color=ROT).move_to(gespiegelt(A) + V(0.3, 0.25))
        self.play(FadeIn(a2), FadeIn(a2l))
        self.pause(2.0)

        # 4 – B und C
        self.schritt("Genau gleich mit B (2 Häuschen) und C (1 Häuschen).")
        self.play(FadeOut(zahlen), FadeOut(zahlen2))
        rest = VGroup()
        for p, n, d in ((B, "B'", V(0.3, -0.2)), (C, "C'", V(-0.05, 0.35))):
            l = Line(p, gespiegelt(p), color=ROT, stroke_width=4)
            self.play(Create(l), run_time=1.0)
            pt, lb = punkt(gespiegelt(p), ROT, 0.09), Text(n, font_size=24, color=ROT).move_to(gespiegelt(p) + d)
            self.play(FadeIn(pt), FadeIn(lb), run_time=0.5)
            rest.add(l, pt, lb)
        self.pause(2.0)

        # 5 – verbinden
        self.schritt("Bildpunkte verbinden. Das Bild ist umgeklappt, aber genau gleich gross.")
        self.play(FadeIn(so[4]))
        bild = Polygon(gespiegelt(A), gespiegelt(B), gespiegelt(C), color=TINTE, stroke_width=4, fill_color=GELB, fill_opacity=0.6)
        self.play(DrawBorderThenFill(bild), run_time=1.2)
        self.play(FadeOut(hin), FadeOut(weiter), FadeOut(rest[0]), FadeOut(rest[3]), FadeOut(rw))
        self.pause(2.0)

        # 6 – Merksatz
        self.schritt("Merke: Jeder Punkt hat genau gegenüber seinen Spiegelpunkt – gleich weit weg.")
        self.merksatz(so[1:])
        self.pause(3.5)
