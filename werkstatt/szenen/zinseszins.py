from matheo_stil import *

META = {
    "id": "zinseszins-wachstum",
    "titel": "Zinseszins – auch der Zins bringt Zins",
    "lernziele": ["M3K4-4a-7"],
    "uebungen": ["m3-4a-zinseszins", "m3-6a-faktor"],
    "kernidee": "Bleibt der Zins auf dem Konto, bekommt man im nächsten Jahr auch Zins auf den Zins. "
                "Jedes Jahr wird das Kapital mit demselben Faktor multipliziert (5 % → mal 1.05).",
    "merksatz": "Kapital nach n Jahren = Startkapital · 1.05ⁿ (bei 5 %)",
}

GOLD = "#C2850C"
BASIS = -2.0
S = 0.0022           # Höhe pro Franken
XS = [-5.4, -4.0, -2.6, -1.2]
BW = 0.9
WERTE = [1000, 1050, 1102.50, 1157.63]
FARBEN = [GRUEN, VIOLETT, ROT]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zins auf Zins")
        X = 3.5
        boden = Line(V(-6.1, BASIS), V(-0.5, BASIS), stroke_width=3)
        start = kasten(XS[0] - BW / 2, BASIS, BW, 1000 * S, BLAU, 0.6)
        tl = VGroup(*[Text(t, font_size=22).move_to(V(x, BASIS - 0.3)) for t, x in zip(["Start", "Jahr 1", "Jahr 2", "Jahr 3"], XS)])
        w0 = formel("1000", 28).move_to(V(XS[0], BASIS + 1000 * S + 0.25))

        # 1
        self.schritt("1000 Fr. liegen 3 Jahre auf der Bank. Zinssatz 5 %. Der Zins bleibt auf dem Konto.")
        self.play(Create(boden), FadeIn(tl[0]))
        self.play(FadeIn(start), Write(w0))
        self.pause(2.5)

        saeulen = [start]
        texte = ["Jahr 1: 5 % von 1000 Fr. sind 50 Fr. Neues Kapital: 1050 Fr.",
                 "Jahr 2: Jetzt gibt es Zins auf 1050 Fr.: 52.50 Fr. Der Zins bringt selbst Zins!",
                 "Jahr 3: 5 % von 1102.50 Fr. sind 55.13 Fr. Neues Kapital: 1157.63 Fr."]
        rechn = [r"1000 + 50 = 1050", r"1050 + 52.50 = 1102.50", r"1102.50 + 55.13 = 1157.63"]
        for j in range(3):
            self.schritt(texte[j])
            alt = saeulen[-1].copy()
            self.play(alt.animate.move_to(V(XS[j + 1], alt.get_center()[1])), FadeIn(tl[j + 1]))
            zins = WERTE[j + 1] - WERTE[j]
            dazu = kasten(XS[j + 1] - BW / 2, BASIS + WERTE[j] * S, BW, zins * S, FARBEN[j], 0.8)
            self.play(GrowFromEdge(dazu, DOWN))
            wert = formel(f"{WERTE[j + 1]:.2f}".replace(".00", ""), 28).move_to(V(XS[j + 1], BASIS + WERTE[j + 1] * S + 0.25))
            r = formel(rechn[j], 36, color=FARBEN[j]).move_to(V(X, 2.1 - 0.75 * j))
            self.play(Write(wert), Write(r))
            saeulen.append(VGroup(alt, dazu))
            self.pause(2.5)

        # 5
        f = formel(r"1000 \cdot 1.05 \cdot 1.05 \cdot 1.05 \approx 1157.63", 34, color=GOLD).move_to(V(X, -0.3))
        self.schritt("Schneller: Jedes Jahr mal 1.05. Also 1000 · 1.05 · 1.05 · 1.05 ≈ 1157.63 Fr.")
        self.play(Write(f))
        self.pause(3.0)

        # 6
        k = formel(r"1000 \cdot 1.05^3", 50).move_to(V(X, -1.5))
        self.schritt("Merke: Mit Zinseszins wird das Kapital jedes Jahr mit dem gleichen Faktor vervielfacht.")
        self.play(Write(k))
        self.merksatz(k)
        self.pause(3.5)
