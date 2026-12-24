from matheo_stil import *

META = {
    "id": "aehnlichkeit-faktor",
    "titel": "Ähnliche Figuren – mit dem Faktor rechnen",
    "lernziele": ["M3K2-2a-2", "M3K2-2a-4", "M3K2-2a-1"],
    "uebungen": ["m3-2a-1", "m3-2a-faktor"],
    "kernidee": "Ähnliche Figuren haben die gleiche Form: gleiche Winkel, und alle Seiten sind mit demselben Faktor "
                "vergrössert. Den Faktor findet man an einem Seitenpaar, dann rechnet man jede Seite damit.",
    "merksatz": "Faktor k = neue Seite : alte Seite. Jede Seite mal k. Zurück: durch k.",
}

S = 0.85     # 1 cm im Bild
A0, B0 = V(-6.3, -2.0), V(-3.8, -2.0)       # rechte Winkel unten links


def dreieck(o, k, farbe):
    a, b, c = o, o + V(2 * k * S, 0), o + V(0, 1.5 * k * S)
    return a, b, c, Polygon(a, b, c, color=TINTE, stroke_width=4, fill_color=farbe, fill_opacity=0.5)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ähnliche Figuren")
        X = 3.5
        a1, b1, c1, d1 = dreieck(A0, 1, GELB)
        a2, b2, c2, d2 = dreieck(B0, 2, GELB)
        lk = [formel(t, 30).move_to(p) for t, p in ((r"2\ \text{cm}", (a1 + b1) / 2 + V(0, -0.3)),
                                                   (r"1.5", (a1 + c1) / 2 + V(-0.4, 0)),
                                                   (r"2.5", (b1 + c1) / 2 + V(0.35, 0.2)))]
        lg = [formel(t, 30).move_to(p) for t, p in ((r"4\ \text{cm}", (a2 + b2) / 2 + V(0, -0.3)),
                                                   (r"3", (a2 + c2) / 2 + V(-0.3, 0)))]
        frage = formel("?", 40, color=ROT).move_to((b2 + c2) / 2 + V(0.35, 0.3))

        # 1
        self.schritt("Zwei Dreiecke mit der gleichen Form. Das grosse ist eine Vergrösserung.")
        self.play(DrawBorderThenFill(d1), DrawBorderThenFill(d2))
        self.play(*[FadeIn(t) for t in lk + lg], FadeIn(frage))
        self.pause(2.5)

        # 2 – Winkel
        boegen = VGroup()
        for (s, p1, p2), f in zip(((b1, a1, c1), (c1, a1, b1)), (ROT, BLAU)):
            boegen.add(winkelbogen(s, p1, p2, 0.45, f))
        for (s, p1, p2), f in zip(((b2, a2, c2), (c2, a2, b2)), (ROT, BLAU)):
            boegen.add(winkelbogen(s, p1, p2, 0.6, f))
        rw = VGroup(rechter_winkel(a1, b1, c1, 0.22), rechter_winkel(a2, b2, c2, 0.3))
        self.schritt("Gleiche Form heisst: Alle Winkel sind gleich gross. Nur die Grösse ist anders.")
        self.play(Create(boegen), Create(rw))
        self.pause(2.5)

        # 3 – Faktor
        k1 = formel(r"k = 4 : 2 = 2", 50, color=VIOLETT).move_to(V(X, 2.0))
        self.schritt("Schritt 1: Den Faktor finden. Zwei passende Seiten teilen: 4 cm : 2 cm = 2.")
        self.play(Indicate(lk[0], color=VIOLETT), Indicate(lg[0], color=VIOLETT))
        self.play(Write(k1))
        self.pause(2.5)

        # 4 – Probe
        k2 = formel(r"1.5 \cdot 2 = 3\ \checkmark", 40).move_to(V(X, 0.9))
        self.schritt("Jede Seite ist 2-mal so lang. Prüfen: 1.5 cm · 2 = 3 cm. Stimmt!")
        self.play(Indicate(lk[1], color=VIOLETT), Indicate(lg[1], color=VIOLETT))
        self.play(Write(k2))
        self.pause(2.5)

        # 5 – fehlende Seite
        k3 = formel(r"2.5 \cdot 2 = 5\ \text{cm}", 46, color=ROT).move_to(V(X, -0.2))
        fuenf = formel(r"5", 40, color=ROT).move_to(frage)
        self.schritt("Schritt 2: Die fehlende Seite. 2.5 cm mal 2 = 5 cm.")
        self.play(Indicate(lk[2], color=ROT))
        self.play(Write(k3))
        self.play(ReplacementTransform(frage, fuenf))
        self.pause(2.5)

        # 6 – zurück
        k4 = formel(r"\text{gross} \to \text{klein: durch } 2", 40).move_to(V(X, -1.4))
        self.schritt("Vom grossen zum kleinen Dreieck geht es umgekehrt: durch 2 teilen.")
        self.play(Write(k4))
        self.merksatz(k1)
        self.pause(3.5)
