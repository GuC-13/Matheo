from matheo_stil import *

META = {
    "id": "zeit-rechnet-mit-60",
    "titel": "Zeit rechnet mit 60 – Stunden und Minuten",
    "lernziele": ["M1K3-3b-2"],
    "uebungen": ["3b-zeitum", "3b-zeitrechnen", "3b-zeit"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Eine Stunde hat 60 Minuten, nicht 100. Darum ist 0.5 h = 30 min, und beim Addieren "
                "wird zuerst bis zur vollen Stunde aufgefüllt.",
    "merksatz": "1 h = 60 min. 0.5 h = 30 min, 0.25 h = 15 min. Beim Addieren: zuerst zur vollen Stunde auffüllen.",
}

BX, BW, BY, BH = -4.5, 9.0, 1.45, 0.7        # Stundenbalken


def bx(minuten):
    return BX + BW * minuten / 60


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zeit rechnet mit 60")

        # 1 — Stundenbalken
        balken = Rectangle(width=BW, height=BH, color=TINTE, stroke_width=4).move_to(V(0, BY))
        teile = VGroup(*[Line(V(bx(m), BY - BH / 2), V(bx(m), BY + BH / 2), stroke_width=2) for m in range(10, 60, 10)])
        skala = VGroup(*[formel(str(m), 28).move_to(V(bx(m), BY - 0.65)) for m in range(0, 61, 10)])
        einheit = Text("min", font_size=24).move_to(V(bx(60) + 0.7, BY - 0.65))
        t1 = formel(r"1\ \text{h} = 60\ \text{min}", 48).move_to(V(0, BY + 0.85))
        self.schritt("Eine Stunde hat 60 Minuten – nicht 100. Der Balken zeigt eine ganze Stunde.")
        self.play(Create(balken), Write(t1))
        self.play(Create(teile), FadeIn(skala, einheit))
        self.pause(2.5)

        # 2 — halbe Stunde
        halb = Rectangle(width=BW / 2, height=BH, stroke_width=0, fill_color=BLAU, fill_opacity=0.6).move_to(V(bx(15), BY))
        f1 = formel(r"0.5\ \text{h} = 30\ \text{min}", 44, color=BLAU).move_to(V(-3.6, -0.15))
        self.schritt("Die halbe Stunde: 0.5 h ist die Hälfte von 60 Minuten, also 30 min.")
        self.play(GrowFromEdge(halb, LEFT)); self.add(teile, balken)
        self.play(Write(f1))
        self.pause(2.5)

        # 3 — 1.5 h
        f2 = formel(r"1.5\ \text{h} = 1\ \text{h}\ 30\ \text{min}", 44).move_to(V(2.9, -0.15))
        falsch = formel(r"1\ \text{h}\ 50\ \text{min}", 40, color=GRAU).move_to(V(2.9, -0.9))
        kreuz = Line(falsch.get_corner(DL) + V(-0.1, -0.05), falsch.get_corner(UR) + V(0.1, 0.05), color=ROT, stroke_width=6)
        self.schritt("Darum: 1.5 h sind 1 h 30 min – und nicht 1 h 50 min!")
        self.play(Write(f2))
        self.play(FadeIn(falsch))
        self.play(Create(kreuz))
        self.pause(3)

        # 4 — Viertelstunde
        viertel = Rectangle(width=BW / 4, height=BH, stroke_width=0, fill_color=GELB, fill_opacity=0.85).move_to(V(bx(7.5), BY))
        f3 = formel(r"0.25\ \text{h} = 15\ \text{min}", 44, color="#B07A00").move_to(V(-3.6, -0.9))
        self.schritt("Eine Viertelstunde: 0.25 h ist ein Viertel von 60 Minuten, also 15 min.")
        self.play(FadeOut(falsch, kreuz), GrowFromEdge(viertel, LEFT)); self.add(teile, balken)
        self.play(Write(f3))
        self.pause(2.5)

        # 5 — addieren: auffüllen
        ZY = -2.45
        tx = lambda m: -4.0 + 0.16 * m            # m = Minuten nach 9:45
        strahl = Arrow(V(-5.2, ZY), V(5.4, ZY), buff=0, stroke_width=4, color=TINTE, max_tip_length_to_length_ratio=0.02)
        marken = {m: Line(V(tx(m), ZY - 0.14), V(tx(m), ZY + 0.14), stroke_width=4) for m in (0, 15, 40)}
        zeiten = {0: formel("9{:}45", 34).move_to(V(tx(0), ZY - 0.45)),
                  15: formel("10{:}00", 34, color=ROT).move_to(V(tx(15), ZY - 0.45)),
                  40: formel("10{:}25", 38, color=BLAU).move_to(V(tx(40), ZY - 0.45))}
        aufgabe = formel(r"9{:}45\ \text{Uhr} + 40\ \text{min} = \ ?", 40).move_to(V(2.9, -0.9))
        self.schritt("Zeiten addieren: 9:45 Uhr + 40 min. Zuerst auffüllen bis zur vollen Stunde.")
        self.play(Write(aufgabe), Create(strahl), Create(marken[0]), FadeIn(zeiten[0]))
        b1 = ArcBetweenPoints(V(tx(0), ZY + 0.15), V(tx(15), ZY + 0.15), angle=-PI / 2, color=ROT, stroke_width=5)
        l1 = formel("+15", 34, color=ROT).next_to(b1, UP, buff=0.08)
        self.play(Create(b1), Write(l1), Create(marken[15]), FadeIn(zeiten[15]))
        self.pause(2.5)

        # 6 — Rest
        b2 = ArcBetweenPoints(V(tx(15), ZY + 0.15), V(tx(40), ZY + 0.15), angle=-PI / 4, color=BLAU, stroke_width=5)
        l2 = formel("+25", 34, color=BLUE_E).next_to(b2, UP, buff=0.08)
        loesung = formel(r"9{:}45\ \text{Uhr} + 40\ \text{min} = 10{:}25\ \text{Uhr}", 40).move_to(aufgabe)
        self.schritt("Von den 40 min sind 15 verbraucht. Die restlichen 25 min führen zu 10:25 Uhr.")
        self.play(Create(b2), Write(l2), Create(marken[40]), FadeIn(zeiten[40]))
        self.play(ReplacementTransform(aufgabe, loesung))
        self.merksatz(loesung)
        self.pause(3.5)
