from matheo_stil import *

META = {
    "id": "rabatt-nettopreis",
    "titel": "Rabatt berechnen – vom Bruttopreis zum Nettopreis",
    "lernziele": ["M2K5-5a-1", "M2K5-5a-2"],
    "uebungen": ["m2-5a-rabatt", "m2-5a-rabattpct", "m2-5a-brutto"],
    "kernidee": "Der Bruttopreis ist 100 %. Zuerst rechnet man aus, wie viele Franken der Rabatt ist, "
                "dann zieht man ihn ab. Was übrig bleibt, ist der Nettopreis.",
    "merksatz": "Nettopreis = Bruttopreis − Rabatt. 25 % Rabatt: Man bezahlt noch 75 %.",
}

X0, E = -5.2, 1.0              # Balken: 1 Einheit = 10 Fr.
Y = 0.9


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel kostet es mit Rabatt?")
        teile = [kasten(X0 + 2 * i, Y - 0.45, 2, 0.9, GRUEN, 0.55) for i in range(4)]
        ganz = kasten(X0, Y - 0.45, 8, 0.9, GRUEN, 0.55)
        klammer = Brace(ganz, UP, color=TINTE).shift(UP * 0.05)
        oben = formel(r"80\ \text{Fr.} = 100\,\%", 40).next_to(klammer, UP, buff=0.12)

        # 1
        self.schritt("Schuhe kosten 80 Fr. Das ist der Bruttopreis. Er zählt als 100 %.")
        self.play(GrowFromEdge(ganz, LEFT), run_time=1.2)
        self.play(GrowFromCenter(klammer), Write(oben))
        self.pause(2.5)

        # 2
        pr = [formel(r"25\,\%", 32).move_to(t.get_center() + RIGHT * 0.12 * i) for i, t in enumerate(teile)]
        breit = Brace(Line(V(X0, Y + 0.45), V(X0 + 8.36, Y + 0.45)), UP, color=TINTE).shift(UP * 0.05)
        self.schritt("Es gibt 25 % Rabatt. 25 % ist ein Viertel. Wir teilen den Balken in 4 Teile.")
        self.add(*teile)
        self.remove(ganz)
        self.play(*[t.animate.shift(RIGHT * 0.12 * i) for i, t in enumerate(teile)],
                  Transform(klammer, breit), oben.animate.shift(RIGHT * 0.18))
        self.play(*[FadeIn(x) for x in pr])
        self.pause(2.5)

        # 3 – Rabatt in Franken
        r1 = formel(r"\text{Rabatt: } 80 : 4 = 20\ \text{Fr.}", 42, color=ROT).move_to(V(-1.0, -0.6))
        self.schritt("Schritt 1: Rabatt in Franken. Ein Viertel von 80 Fr. ist 80 : 4 = 20 Fr.")
        self.play(teile[3].animate.set_fill(ROT, 0.6))
        self.play(Write(r1))
        self.pause(2.5)

        # 4 – abziehen
        r2 = formel(r"80 - 20 = 60\ \text{Fr.}", 42, color=GRUEN).move_to(V(-1.0, -1.6))
        self.schritt("Schritt 2: Den Rabatt vom Preis abziehen: 80 − 20 = 60 Fr.")
        self.play(VGroup(teile[3], pr[3]).animate.shift(DOWN * 0.3 + RIGHT * 0.8).set_opacity(0.25), run_time=1.0)
        self.play(Write(r2))
        self.pause(2.5)

        # 5 – Nettopreis
        netto = Brace(VGroup(*teile[:3]), DOWN, color=GRUEN)
        nl = formel(r"75\,\%", 34, color=GRUEN).next_to(netto, DOWN, buff=0.1)
        self.schritt("Du bezahlst noch 60 Fr. Das ist der Nettopreis – 3 von 4 Teilen, also 75 %.")
        self.play(FadeOut(r1), r2.animate.move_to(V(3.6, -1.35)))
        self.play(GrowFromCenter(netto), FadeIn(nl))
        self.pause(2.5)

        # 6
        m = formel(r"\text{Nettopreis} = \text{Bruttopreis} - \text{Rabatt}", 40).move_to(V(0, -2.4))
        self.schritt("Merke: Zuerst den Rabatt in Franken ausrechnen, dann abziehen.")
        self.play(Write(m))
        self.merksatz(m)
        self.pause(3.5)
