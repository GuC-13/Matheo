from matheo_stil import *

META = {
    "id": "umgekehrt-proportional",
    "titel": "Umgekehrt proportional – mehr Pumpen, weniger Zeit",
    "lernziele": ["M2K3-3c-1", "M2K3-3c-2"],
    "uebungen": ["m2-3c-1", "m2-3c-sach", "m2-3a-typ"],
    "kernidee": "Doppelt so viele Pumpen brauchen halb so lange. Beim umgekehrten Dreisatz rechnet man rechts das Gegenteil von links: "
                "links mal, rechts durch. Das Produkt der beiden Grössen bleibt gleich.",
    "merksatz": "Umgekehrt proportional: links mal → rechts durch, links durch → rechts mal.",
}

XA, XP = -3.0, -0.4
YR = [1.3, 0.0, -1.3]
GOLD = "#C2850C"


def pfeil(y1, y2, links, text, farbe):
    x = -3.75 if links else 0.6
    b = sprung(V(x, y1 - 0.15), V(x, y2 + 0.15), hoch=not links, farbe=farbe)
    t = formel(text, 34, color=farbe).move_to(V(x + (-0.75 if links else 0.75), (y1 + y2) / 2))
    return VGroup(b, t)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Umgekehrt proportional")
        X = 4.0
        kopf = VGroup(Text("Pumpen", font_size=26, color=BLAU).move_to(V(XA, 2.25)),
                      Text("Stunden", font_size=26, color=BLAU).move_to(V(XP, 2.25)))
        strich = Line(V(-4.0, 1.95), V(0.6, 1.95), stroke_width=2)
        mitte = Line(V(-1.7, 2.4), V(-1.7, -1.8), stroke_width=2)
        a = [formel(t, 44).move_to(V(XA, y)) for t, y in zip(("2", "1", "3"), YR)]
        p = [formel(t, 44).move_to(V(XP, y)) for t, y in zip((r"6\ \text{h}", r"12\ \text{h}", r"4\ \text{h}"), YR)]
        p[2].set_color(ROT)
        frage = formel("?", 44, color=ROT).move_to(V(XP, YR[2]))

        # 1
        self.schritt("2 Pumpen füllen ein Becken in 6 Stunden. Wie lange brauchen 3 Pumpen?")
        self.play(FadeIn(kopf), Create(strich), Create(mitte))
        self.play(Write(a[0]), Write(p[0]))
        self.play(FadeIn(a[2]), FadeIn(frage))
        self.pause(2.5)

        # 2
        r = VGroup(Text("mehr Pumpen", font_size=28), Text("→ weniger Zeit", font_size=28, color=ROT)).arrange(DOWN, buff=0.2).move_to(V(X, 1.6))
        self.schritt("Mehr Pumpen brauchen weniger Zeit. Das heisst umgekehrt proportional.")
        self.play(FadeIn(r))
        self.pause(2.5)

        # 3
        self.schritt("Schritt 1: Zuerst für 1 Pumpe. Von 2 auf 1 heisst: durch 2.")
        self.play(FadeOut(a[2]), FadeOut(frage))
        l1 = pfeil(YR[0], YR[1], True, ":2", VIOLETT)
        self.play(Create(l1[0]), FadeIn(l1[1]))
        self.play(Write(a[1]))
        self.pause(2.0)

        # 4
        self.schritt("1 Pumpe allein braucht doppelt so lange: rechts mal 2. 6 · 2 = 12 Stunden.")
        r1 = pfeil(YR[0], YR[1], False, r"\cdot 2", VIOLETT)
        self.play(Create(r1[0]), FadeIn(r1[1]))
        self.play(Write(p[1]))
        self.pause(2.5)

        # 5
        self.schritt("Schritt 2: Von 1 auf 3 Pumpen: mal 3. Die Zeit dafür durch 3: 12 : 3 = 4 Stunden.")
        l2 = pfeil(YR[1], YR[2], True, r"\cdot 3", GRUEN)
        self.play(Create(l2[0]), FadeIn(l2[1]), Write(a[2]))
        r2 = pfeil(YR[1], YR[2], False, ":3", GRUEN)
        self.play(Create(r2[0]), FadeIn(r2[1]))
        self.play(Write(p[2]))
        self.pause(2.5)

        # 6
        pr = formel(r"2 \cdot 6 = 1 \cdot 12 = 3 \cdot 4 = 12", 36, color=GOLD).move_to(V(X, -0.2))
        self.schritt("Probe: Pumpen mal Stunden gibt immer 12. Das bleibt gleich.")
        self.play(Write(pr))
        self.pause(2.5)

        # 7
        self.schritt("Merke: Links mal – rechts durch. Links durch – rechts mal.")
        self.merksatz(VGroup(a[2], p[2]), ROT)
        self.pause(3.5)
