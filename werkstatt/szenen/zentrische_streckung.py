from matheo_stil import *

META = {
    "id": "zentrische-streckung",
    "titel": "Streckung – vom Streckzentrum aus vergrössern",
    "lernziele": ["M3K2-2b-1", "M3K2-2b-2", "M3K2-2a-3"],
    "uebungen": ["m3-2a-1", "m3-2a-faktor"],
    "kernidee": "Bei der (zentrischen) Streckung zieht man vom Streckzentrum Z Strahlen durch jeden Eckpunkt. Der Bildpunkt "
                "liegt (k = Streckfaktor) k-mal so weit von Z entfernt. k > 1 vergrössert, 0 < k < 1 verkleinert. Bild und Original sind ähnlich, "
                "entsprechende Seiten sind parallel.",
    "merksatz": "Bildpunkt: k-mal so weit vom Streckzentrum. Bild und Original sind ähnlich.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Streckung")
        Z = V(-5.6, -1.8)
        E = [V(-4.4, -1.2), V(-3.4, -1.4), V(-3.9, -0.3)]
        X = 3.4

        # 1
        self.schritt("Ein Dreieck wird vom Streckzentrum Z aus vergrössert. Der Streckfaktor ist k = 2.")
        d = Polygon(*E, color=BLAU, fill_color=BLAU, fill_opacity=0.3, stroke_width=4)
        self.play(FadeIn(punkt(Z, TINTE, 0.09)), FadeIn(formel("Z", 30).next_to(Z, DL, 0.1)), Create(d))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Von Z aus einen Strahl durch jeden Eckpunkt ziehen.")
        strahlen = VGroup(*[Line(Z, Z + 2.4 * (e - Z), color=GRAU, stroke_width=2) for e in E])
        self.play(LaggedStart(*[Create(s) for s in strahlen], lag_ratio=0.3))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Den Abstand von Z verdoppeln. Dort liegt der Bildpunkt.")
        B = [Z + 2 * (e - Z) for e in E]
        for e, b in zip(E, B):
            l1 = Line(Z, e, color=GRUEN, stroke_width=6)
            l2 = Line(e, b, color=GELB, stroke_width=6)
            self.play(Create(l1), run_time=0.5)
            self.play(Create(l2), FadeIn(punkt(b, ROT, 0.08)), run_time=0.5)
            self.play(FadeOut(l1), FadeOut(l2), run_time=0.3)
        self.pause(1.0)

        # 4
        self.schritt("Schritt 3: Bildpunkte verbinden. Das Bild ist ähnlich, die Seiten sind parallel.")
        d2 = Polygon(*B, color=ROT, fill_color=ROT, fill_opacity=0.2, stroke_width=4)
        self.play(Create(d2))
        self.play(Indicate(VGroup(Line(E[0], E[1]), Line(B[0], B[1])), color=VIOLETT))
        self.pause(2.0)

        # 5
        self.schritt("k grösser als 1 vergrössert, k zwischen 0 und 1 verkleinert. k = 0.5 halbiert.")
        t1 = formel(r"k > 1:\ \text{grösser}", 38, color=ROT).move_to(V(X, 1.9))
        t2 = formel(r"0 < k < 1:\ \text{kleiner}", 38, color=BLAU).move_to(V(X, 1.1))
        d3 = Polygon(*[Z + 0.5 * (e - Z) for e in E], color=VIOLETT, fill_color=VIOLETT, fill_opacity=0.3, stroke_width=3)
        self.play(Write(t1), Write(t2), Create(d3))
        self.pause(2.0)

        # 6
        m = Text("Bildpunkt: k-mal so weit\nvom Streckzentrum entfernt", font_size=28).move_to(V(X, -0.6))
        self.schritt("Merke: Jeder Bildpunkt liegt k-mal so weit vom Streckzentrum wie der Originalpunkt.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
