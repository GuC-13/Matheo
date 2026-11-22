from matheo_stil import *

META = {
    "id": "dreisatz-proportional",
    "titel": "Dreisatz – zuerst für 1 Stück rechnen",
    "lernziele": ["M2K3-3b-2", "M2K3-3b-1"],
    "uebungen": ["m2-3b-1", "m2-3b-sach", "m2-3b-preisvergleich"],
    "kernidee": "Bei proportionalen Grössen rechnet man links und rechts immer dasselbe: zuerst auf 1 Stück "
                "zurück (teilen), dann auf die gesuchte Anzahl (malnehmen).",
    "merksatz": "Zuerst auf 1 zurückrechnen, dann auf die gesuchte Menge. Links und rechts immer dasselbe rechnen.",
}

XA, XP = -2.6, 0.0                 # Spalten Anzahl / Preis
YR = [1.3, 0.0, -1.3]              # Zeilen


def broetchen(n, y):
    return VGroup(*[Ellipse(width=0.5, height=0.34, color=TINTE, stroke_width=2, fill_color=GELB, fill_opacity=0.9)
                    .move_to(V(2.6 + 0.62 * i, y)) for i in range(n)])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Dreisatz")
        kopf = VGroup(Text("Brötchen", font_size=26, color=BLAU).move_to(V(XA, 2.25)),
                      Text("Preis", font_size=26, color=BLAU).move_to(V(XP, 2.25)))
        strich = Line(V(-3.6, 1.95), V(1.0, 1.95), stroke_width=2)
        mitte = Line(V(-1.3, 2.4), V(-1.3, -1.8), stroke_width=2)
        a = [formel(t, 44).move_to(V(XA, y)) for t, y in zip(("3", "1", "5"), YR)]
        p = [formel(t, 44).move_to(V(XP, y)) for t, y in
             zip((r"2.40\ \text{Fr.}", r"0.80\ \text{Fr.}", r"4.00\ \text{Fr.}"), YR)]
        p[2].set_color(ROT)
        frage = formel("?", 44, color=ROT).move_to(V(XP, YR[2]))

        def pfeil(y1, y2, links, text, farbe):
            x = -3.35 if links else 1.0
            b = sprung(V(x, y1 - 0.15), V(x, y2 + 0.15), hoch=not links, farbe=farbe)
            t = formel(text, 34, color=farbe).move_to(V(x + (-0.75 if links else 0.75), (y1 + y2) / 2))
            return VGroup(b, t)

        # 1
        self.schritt("3 Brötchen kosten 2.40 Fr. Wie viel kosten 5 Brötchen?")
        self.play(FadeIn(kopf), Create(strich), Create(mitte))
        self.play(Write(a[0]), Write(p[0]), FadeIn(broetchen(3, YR[0])))
        self.play(FadeIn(a[2]), FadeIn(frage), FadeIn(broetchen(5, YR[2])))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Zuerst für 1 Brötchen rechnen. Von 3 auf 1 heisst: durch 3.")
        self.play(FadeOut(a[2]), FadeOut(frage))
        l1 = pfeil(YR[0], YR[1], True, ":3", VIOLETT)
        self.play(Create(l1[0]), FadeIn(l1[1]))
        self.play(Write(a[1]), FadeIn(broetchen(1, YR[1])))
        self.pause(2.0)

        # 3
        self.schritt("Beim Preis genauso: 2.40 Fr. durch 3 = 0.80 Fr. für 1 Brötchen.")
        r1 = pfeil(YR[0], YR[1], False, ":3", VIOLETT)
        self.play(Create(r1[0]), FadeIn(r1[1]))
        self.play(Write(p[1]))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 2: Von 1 auf 5 Brötchen heisst: mal 5.")
        l2 = pfeil(YR[1], YR[2], True, r"\cdot 5", GRUEN)
        self.play(Create(l2[0]), FadeIn(l2[1]))
        self.play(Write(a[2]))
        self.pause(2.0)

        # 5
        self.schritt("Beim Preis auch mal 5: 0.80 Fr. · 5 = 4.00 Fr. So viel kosten 5 Brötchen.")
        r2 = pfeil(YR[1], YR[2], False, r"\cdot 5", GRUEN)
        self.play(Create(r2[0]), FadeIn(r2[1]))
        self.play(Write(p[2]))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Was du links rechnest, rechnest du rechts genauso.")
        self.merksatz(VGroup(a[2], p[2]), ROT)
        self.pause(3.5)
