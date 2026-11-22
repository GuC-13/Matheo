from matheo_stil import *

META = {
    "id": "terme-zusammenfassen",
    "titel": "Terme zusammenfassen – gleiche Variablen gehören zusammen",
    "lernziele": ["M1K8-8a-2", "M3K6-6a-4"],
    "uebungen": ["8a-1", "8a-gleichwertig"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Jede Variable steht für eine eigene Grösse. Gleichartige Summanden darf man umordnen und zählen; "
                "verschiedene Variablen bleiben getrennt.",
    "merksatz": "Nur gleichartige Summanden zusammenfassen: 3a + 2b + 2a + b = 5a + 3b.",
}

WA, WB, HH, L = 1.2, 0.72, 0.5, 0.08
FOLGE = "aaabbaab"                      # 3a + 2b + 2a + b


def stab(art):
    r = Rectangle(width=WA if art == "a" else WB, height=HH, color=TINTE, stroke_width=3,
                  fill_color=BLAU if art == "a" else GELB, fill_opacity=0.7)
    t = formel(art, 30).move_to(r)
    return VGroup(r, t)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Terme zusammenfassen")

        # 1 — Term
        term = MathTex("3a", "+", "2b", "+", "2a", "+", "b", font_size=60).move_to(V(0, 2.2))
        self.schritt("Ein Term mit zwei Variablen: 3a + 2b + 2a + b. Lässt er sich kürzer schreiben?")
        self.play(Write(term))
        self.pause(2.5)

        # 2 — Stäbe
        staebe, x = [], -5.0
        for i, art in enumerate(FOLGE):
            if i in (3, 5, 7):
                x += 0.35
            s = stab(art)
            s.move_to(V(x + s.width / 2, 0.9))
            x += s.width + L
            staebe.append(s)
        self.schritt("a und b sind zwei verschiedene Längen. Der Term ist eine Kette aus solchen Stäben.")
        gruppen = [staebe[0:3], staebe[3:5], staebe[5:7], staebe[7:8]]
        for g, teil in zip(gruppen, (term[0], term[2], term[4], term[6])):
            self.play(Indicate(teil, color=ROT), *[FadeIn(s, shift=DOWN * 0.3) for s in g], run_time=0.9)
        self.pause(2)

        # 3 — umordnen
        ziel, x = {}, -4.6
        reihenfolge = [i for i, a in enumerate(FOLGE) if a == "a"] + [i for i, a in enumerate(FOLGE) if a == "b"]
        for n, i in enumerate(reihenfolge):
            if n == 5:
                x += 0.5
            ziel[i] = V(x + staebe[i].width / 2, -0.5)
            x += staebe[i].width + L
        self.schritt("Beim Addieren darf man die Reihenfolge tauschen: gleiche Stäbe zusammenlegen.")
        self.play(*[staebe[i].animate.move_to(ziel[i]) for i in range(8)], run_time=2.5)
        self.pause(2)

        # 4 — zählen
        ga = VGroup(*[staebe[i] for i in reihenfolge[:5]])
        gb = VGroup(*[staebe[i] for i in reihenfolge[5:]])
        ka = Brace(ga, DOWN, color=TINTE, buff=0.1)
        kb = Brace(gb, DOWN, color=TINTE, buff=0.1)
        ta = formel("5a", 48, color=BLAU).next_to(ka, DOWN, buff=0.1)
        tb = formel("3b", 48, color="#B07A00").next_to(kb, DOWN, buff=0.1)
        self.schritt("Zählen: 5 Stäbe a und 3 Stäbe b. Der Term heisst also 5a + 3b.")
        self.play(GrowFromCenter(ka), Write(ta))
        self.play(GrowFromCenter(kb), Write(tb))
        erg = MathTex("=", "5a", "+", "3b", font_size=60).next_to(term, RIGHT, buff=0.3)
        self.play(term.animate.shift(LEFT * 1.6), run_time=0.6)
        erg.next_to(term, RIGHT, buff=0.3)
        self.play(Write(erg))
        self.pause(2.5)

        # 5 — nicht 8ab
        falsch = formel("8ab", 48, color=GRAU).move_to(V(5.3, 0.9))
        kreuz = streichen(falsch)
        self.schritt("Weiter geht es nicht: a und b sind verschieden. 5a + 3b ist nicht 8ab!")
        self.play(FadeIn(falsch))
        self.play(Create(kreuz))
        self.pause(3)

        # 6 — Merksatz
        self.schritt("Gleichartige Summanden zusammenfassen – verschiedene Variablen getrennt lassen.")
        self.merksatz(VGroup(term, erg))
        self.pause(3.5)
