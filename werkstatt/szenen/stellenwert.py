from matheo_stil import *

META = {
    "id": "grosse-zahlen-stellenwert",
    "titel": "Grosse Zahlen lesen – Dreiergruppen und Stellenwerttafel",
    "lernziele": ["M1K2-2a-3"],
    "uebungen": ["2a-stellenwert", "2a-grosse-zahlen"],
    "kernidee": "Grosse Zahlen von rechts in Dreiergruppen teilen: Einer, Tausender, Millionen. Jede Ziffer hat "
                "ihren Stellenwert. Auf dem Zahlenstrahl liegt die Zahl zwischen zwei runden Nachbarn.",
    "merksatz": "Von rechts in Dreiergruppen teilen: E – T – Mio. Dann Gruppe für Gruppe lesen.",
}

KOPF = ["Mio", "HT", "ZT", "T", "H", "Z", "E"]
ZIFF = ["4", "3", "0", "7", "0", "5", "2"]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Grosse Zahlen lesen")
        zahl = Text("4307052", font_size=60).move_to(V(0, 2.0))

        # 1
        self.schritt("Wie liest man diese Zahl? Alles hintereinander ist schwer zu lesen.")
        self.play(FadeIn(zahl))
        self.pause(2.0)

        # 2
        z2 = Text("4 307 052", font_size=60).move_to(V(0, 2.0))
        self.schritt("Schritt 1: Von rechts her in Dreiergruppen teilen.")
        self.play(ReplacementTransform(zahl, z2))
        self.pause(1.5)

        # 3
        w = 1.1
        x0 = -3.3
        zellen = VGroup()
        for i, (k, z) in enumerate(zip(KOPF, ZIFF)):
            farbe = ROT if i == 0 else (BLAU if i < 4 else GRUEN)
            kz = kasten(x0 + i * w, 0.75, w, 0.6, farbe, 0.35)
            zz = kasten(x0 + i * w, 0.15, w, 0.6, None, 0)
            zellen.add(VGroup(kz, Text(k, font_size=24).move_to(kz), zz, Text(z, font_size=34).move_to(zz)))
        self.schritt("Schritt 2: In die Stellenwerttafel eintragen. Rot: Millionen, Blau: Tausender, Grün: Einer.")
        self.play(LaggedStart(*[FadeIn(c) for c in zellen], lag_ratio=0.15))
        self.pause(2.5)

        # 4
        lesen = VGroup(*[Text(t, font_size=34, color=f) for t, f in (("4 Millionen", ROT), ("307 Tausend", BLAU), ("52", GRUEN))]
                       ).arrange(RIGHT, buff=0.4, aligned_edge=UP).move_to(V(0, -0.75))
        self.schritt("Schritt 3: Gruppe für Gruppe lesen: vier Millionen dreihundertsiebentausend zweiundfünfzig.")
        self.play(Write(lesen), run_time=2.0)
        self.pause(2.5)

        # 5
        self.schritt("Auf dem Zahlenstrahl liegt sie zwischen 4 Millionen und 5 Millionen, nahe bei 4.3 Millionen.")
        self.play(FadeOut(zellen))
        nl = NumberLine(x_range=[4000000, 5000000, 100000], length=10, include_numbers=False,
                        color=TINTE, stroke_width=3).move_to(V(0, 0.4))
        l4 = Text("4 Mio", font_size=24).next_to(nl.n2p(4000000), DOWN, 0.25)
        l5 = Text("5 Mio", font_size=24).next_to(nl.n2p(5000000), DOWN, 0.25)
        self.play(Create(nl), FadeIn(l4), FadeIn(l5))
        pf = Arrow(nl.n2p(4307052) + UP * 1.0, nl.n2p(4307052), buff=0.05, color=ROT, stroke_width=5)
        self.play(GrowArrow(pf))
        self.pause(2.5)

        # 6
        m = Text("Von rechts in Dreiergruppen teilen,\ndann Gruppe für Gruppe lesen.", font_size=28).move_to(V(0, -2.1))
        self.schritt("Merke: Von rechts in Dreiergruppen teilen, dann Gruppe für Gruppe lesen.")
        self.play(FadeOut(lesen), FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
