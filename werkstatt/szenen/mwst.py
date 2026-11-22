from matheo_stil import *

META = {
    "id": "mehrwertsteuer",
    "titel": "Mehrwertsteuer – 8,1 % kommen dazu",
    "lernziele": ["M2K5-5a-4"],
    "uebungen": ["m2-5a-mwst", "m2-5a-mwst-anteil", "m2-5a-brutto"],
    "kernidee": "Der Preis ohne MWST ist 100 %. Die MWST (in der Schweiz meist 8,1 %) kommt dazu: Der Verkaufspreis "
                "ist 108,1 %. Rückwärts: Verkaufspreis durch 1,081 gibt den Anteil des Anbieters.",
    "merksatz": "Verkaufspreis = 108,1 %. Anbieter: 100 %, MWST: 8,1 %.",
}

K = 0.05


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Mehrwertsteuer")
        X = 3.2

        # 1
        self.schritt("Ein Velo kostet ohne Mehrwertsteuer 500 Fr. Das sind 100 %.")
        b = Rectangle(width=100 * K, height=0.7, stroke_width=2, color=TINTE, fill_color=BLAU, fill_opacity=0.5).move_to(V(-6.0 + 50 * K, 1.6))
        tb = Text("100 % = 500 Fr.", font_size=24).move_to(b)
        self.play(GrowFromEdge(b, LEFT), FadeIn(tb))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Die MWST ist 8,1 % davon: 500 · 0,081 = 40,50 Fr.")
        m = Rectangle(width=8.1 * K, height=0.7, stroke_width=2, color=TINTE, fill_color=ROT, fill_opacity=0.6).next_to(b, RIGHT, 0)
        tm = Text("8,1 %", font_size=22, color=ROT).next_to(m, UP, 0.1)
        self.play(GrowFromEdge(m, LEFT), FadeIn(tm))
        f1 = formel(r"500 \cdot 0{,}081 = 40{,}50", 42, color=ROT).move_to(V(X - 0.4, 0.4))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Verkaufspreis = 108,1 %: 500 + 40,50 = 540,50 Fr.")
        f2 = formel(r"500 \cdot 1{,}081 = 540{,}50", 42, color=GRUEN).move_to(V(X - 0.4, -0.5))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Rückwärts: Ein Preis von 108,10 Fr. durch 1,081 gibt 100 Fr. für den Anbieter.")
        f3 = formel(r"108{,}10 : 1{,}081 = 100", 42, color=VIOLETT).move_to(V(-3.0, -0.5))
        f3b = Text("MWST: 8,10 Fr.", font_size=26, color=VIOLETT).move_to(V(-3.0, -1.3))
        self.play(Write(f3))
        self.play(FadeIn(f3b))
        self.pause(2.5)

        # 5
        mk = Text("Verkaufspreis = 108,1 %\nAnbieter 100 % + MWST 8,1 %", font_size=28).move_to(V(X - 0.4, -1.9))
        self.schritt("Merke: Der Verkaufspreis ist 108,1 %. Davon gehören 100 % dem Anbieter und 8,1 % sind MWST.")
        self.play(FadeIn(mk))
        self.merksatz(mk, GRUEN)
        self.pause(3.5)
