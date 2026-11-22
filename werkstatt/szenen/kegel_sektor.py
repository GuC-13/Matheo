from matheo_stil import *

META = {
    "id": "kegel-sektorwinkel",
    "titel": "Kegel aus einem Kreissektor – Winkel und Höhe",
    "lernziele": ["M3K5-5a-1"],
    "uebungen": ["m3-5a-kegel"],
    "kernidee": "Rollt man einen Kreissektor mit Radius s auf, wird der Bogen zum Grundkreis. Darum gilt "
                "r = s · α : 360°. Kleiner Winkel → schmaler, hoher Kegel. Grosser Winkel → breiter, flacher Kegel. "
                "Die Höhe findet man mit Pythagoras: h² = s² − r².",
    "merksatz": "r = s · α : 360°, dann h mit Pythagoras.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Kegel aus einem Kreissektor")
        X = 3.3
        M = V(-4.3, 0.3)

        # 1
        self.schritt("Aus einem Kreissektor mit s = 10 cm und α = 216° rollt man einen Kegel.")
        sek = Sector(radius=1.9, start_angle=PI / 2 - 216 * DEGREES / 2, angle=216 * DEGREES, arc_center=M,
                     color=BLAU, fill_opacity=0.35, stroke_color=BLAU, stroke_width=3)
        l216 = formel(r"216^\circ", 32, color=ROT).move_to(M + V(0, 0.5))
        ls = formel("s = 10", 30, color=BLAU).move_to(M + V(1.0, -0.75))
        deko = VGroup(sek, l216, ls)
        self.play(FadeIn(sek))
        self.play(FadeIn(l216), FadeIn(ls))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Der Bogen wird zum Grundkreis. 216° von 360° sind 60 %.")
        f1 = formel(r"\frac{216}{360} = 0{,}6", 42).move_to(V(X - 0.3, 2.0))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Also ist der Radius 60 % von s: r = 0,6 · 10 = 6 cm.")
        f2 = formel(r"r = 0{,}6 \cdot 10 = 6 \text{ cm}", 42, color=GRUEN).move_to(V(X - 0.3, 1.0))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Höhe mit Pythagoras: h² = 10² − 6² = 64, also h = 8 cm.")
        f3 = formel(r"h = \sqrt{10^2 - 6^2} = 8 \text{ cm}", 42, color=VIOLETT).move_to(V(X - 0.3, 0.0))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        self.schritt("Kleinerer Winkel heisst schmaler und höher. Grösserer Winkel heisst breit und flach.")
        k1 = VGroup(Polygon(V(-5.2, -2.4), V(-4.6, -0.6), V(-4.0, -2.4), color=VIOLETT, fill_opacity=0.25, stroke_width=3))
        k2 = VGroup(Polygon(V(-3.4, -2.4), V(-2.5, -1.6), V(-1.6, -2.4), color=VIOLETT, fill_opacity=0.25, stroke_width=3))
        self.play(deko.animate.scale(0.75).shift(UP * 0.5), Create(k1), Create(k2))
        self.play(FadeIn(Text("kleines α", font_size=22).next_to(k1, RIGHT, 0.05).shift(UP * 0.6)),
                  FadeIn(Text("grosses α", font_size=22).next_to(k2, UP, 0.1)))
        self.pause(2.0)

        # 6
        m = Text("r = s · α : 360°\nh² = s² − r²", font_size=30).move_to(V(X, -1.6))
        self.schritt("Merke: Radius = s mal α durch 360°. Die Höhe mit Pythagoras.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
