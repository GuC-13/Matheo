from matheo_stil import *

META = {
    "id": "term-einsetzen",
    "titel": "Terme mit Variablen – Zahl einsetzen",
    "lernziele": ["M1K2-2b-1", "M1K2-2b-2"],
    "uebungen": ["2b-1", "2b-sachterm", "2b-zwei"],
    "kernidee": "Eine Variable ist ein Platzhalter für eine Zahl. Ein Term beschreibt eine Rechnung für jede Zahl. "
                "Setzt man eine Zahl für die Variable ein, rechnet man den Wert aus (Punkt vor Strich).",
    "merksatz": "Variable durch die Zahl ersetzen, dann ausrechnen.",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zahlen in einen Term einsetzen")
        X = 0.0
        velo = VGroup(Circle(0.45, color=TINTE, stroke_width=4).move_to(V(-5.6, 1.6)), Circle(0.45, color=TINTE, stroke_width=4).move_to(V(-4.2, 1.6)),
                      Line(V(-5.6, 1.6), V(-4.9, 2.2), stroke_width=4), Line(V(-4.9, 2.2), V(-4.2, 1.6), stroke_width=4),
                      Line(V(-4.9, 2.2), V(-4.2, 2.3), stroke_width=4))
        info = VGroup(Text("Grundgebühr: 2 Fr.", font_size=28), Text("pro Stunde: 3 Fr.", font_size=28)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(V(-1.6, 1.8))

        # 1
        self.schritt("Ein Velo mieten: 2 Fr. Grundgebühr und 3 Fr. für jede Stunde.")
        self.play(Create(velo))
        self.play(FadeIn(info))
        self.pause(2.5)

        # 2
        term = MathTex(r"\text{Kosten} = ", "3", r"\cdot", "x", "+", "2", font_size=56).move_to(V(X, 0.4))
        term[3].set_color(ROT)
        lx = Text("x = Anzahl Stunden", font_size=26, color=ROT).move_to(V(4.6, 0.4))
        self.schritt("Die Stunden kennen wir noch nicht. Wir schreiben x dafür: Kosten = 3 · x + 2.")
        self.play(Write(term))
        self.play(FadeIn(lx))
        self.pause(3.0)

        # 3
        e1 = MathTex("3", r"\cdot", "4", "+", "2", font_size=56).move_to(V(X - 0.6, -0.8))
        e1[2].set_color(ROT)
        self.schritt("Schritt 1: Du fährst 4 Stunden. Setze für x die Zahl 4 ein: 3 · 4 + 2.")
        self.play(TransformFromCopy(VGroup(term[1], term[2], term[3], term[4], term[5]), e1))
        self.pause(2.5)

        # 4
        e2 = formel(r"= 12 + 2 = 14\ \text{Fr.}", 56, color=GOLD).next_to(e1, RIGHT, buff=0.25)
        self.schritt("Schritt 2: Ausrechnen, Punkt vor Strich: 3 · 4 = 12, dann 12 + 2 = 14 Fr.")
        self.play(Write(e2))
        self.pause(2.5)

        # 5
        e3 = formel(r"x = 6: \quad 3 \cdot 6 + 2 = 18 + 2 = 20\ \text{Fr.}", 48, color=BLAU).move_to(V(X, -2.0))
        self.schritt("Gleicher Term, andere Zahl: 6 Stunden kosten 3 · 6 + 2 = 20 Fr.")
        self.play(Write(e3))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Für die Variable die Zahl einsetzen und dann ausrechnen.")
        self.merksatz(term)
        self.pause(3.5)
