from matheo_stil import *

META = {
    "id": "zufall-simulieren",
    "titel": "Zufall simulieren – mit dem Würfel ausprobieren",
    "lernziele": ["M2K7-7c-1"],
    "uebungen": ["m2-7c-1", "5-relfreq-pct"],
    "kernidee": "Ist eine Wahrscheinlichkeit schwer zu berechnen, kann man den Zufall nachspielen: Jede Augenzahl "
                "steht für ein Ergebnis. Man wiederholt den Versuch oft und wertet aus – je öfter, desto zuverlässiger.",
    "merksatz": "Simulieren: Zufallsgerät passend wählen, oft wiederholen, Durchschnitt bilden.",
}

WURF = [3, 5, 3, 1, 6, 5, 2, 2, 4]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zufall simulieren")
        X = 3.3

        # 1
        self.schritt("In jeder Müslipackung steckt 1 von 6 Bildern. Wie viele Packungen für alle 6?")
        bilder = VGroup(*[VGroup(Square(0.6, color=TINTE, stroke_width=3), Text(str(i), font_size=26)) for i in range(1, 7)]
                        ).arrange(RIGHT, buff=0.18).move_to(V(-3.4, 2.1))
        self.play(FadeIn(bilder))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Ein Würfel spielt die Packung: Die Augenzahl ist das Bild darin.")
        w = VGroup()
        for i, z in enumerate(WURF):
            t = Text(str(z), font_size=32).move_to(V(-6.0 + 0.6 * i, 1.0))
            w.add(t)
        for i, t in enumerate(w):
            neu = WURF[i] not in WURF[:i]
            if neu:
                t.set_color(GRUEN)
            anis = [FadeIn(t)]
            if neu:
                anis.append(bilder[WURF[i] - 1][0].animate.set_fill(GRUEN, 0.5))
            self.play(*anis, run_time=0.45)
        self.pause(1.0)

        # 3
        self.schritt("Nach 9 Würfen sind alle 6 Bilder da. Ein einziger Versuch sagt aber noch wenig.")
        self.play(FadeIn(Text("→ 9 Packungen", font_size=28, color=GRUEN).move_to(V(0.6, 1.0))))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 2: Den Versuch viele Male wiederholen und notieren.")
        res = Text("9,  14,  12,  17,  11,  21,  13,  15,  10,  16", font_size=30).move_to(V(-3.0, -0.1))
        self.play(Write(res), run_time=2.0)
        self.pause(1.5)

        # 5
        self.schritt("Schritt 3: Den Durchschnitt bilden: etwa 14 Packungen.")
        f = formel(r"138 : 10 \approx 14", 46, color=BLAU).move_to(V(-3.0, -1.1))
        self.play(Write(f))
        self.pause(2.0)

        # 6
        m = Text("Zufallsgerät wählen,\noft wiederholen,\nDurchschnitt bilden", font_size=28).move_to(V(X + 0.9, -1.6))
        self.schritt("Merke: Passendes Zufallsgerät wählen, oft wiederholen und dann auswerten.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
