from matheo_stil import *

META = {
    "id": "drehsymmetrie",
    "titel": "Drehsymmetrie – wie oft deckt sich die Figur?",
    "lernziele": ["M1K1-1b-1", "M1K1-1b-2"],
    "uebungen": ["1b-1", "1d-typ"],
    "kernidee": "Eine Figur ist drehsymmetrisch, wenn sie sich bei einer Drehung um ihr Zentrum schon vor 360° "
                "wieder mit sich selbst deckt. Kleinster Drehwinkel = 360° : Anzahl Deckungen. "
                "Bei 180° heisst sie punktsymmetrisch.",
    "merksatz": "Kleinster Drehwinkel = 360° : Anzahl Deckungen. 180° = punktsymmetrisch.",
}


def vieleck(M, n, r, farbe, start=PI / 2):
    ecken = [M + r * V(np.cos(start + 2 * PI * k / n), np.sin(start + 2 * PI * k / n)) for k in range(n)]
    return Polygon(*ecken, color=TINTE, stroke_width=4, fill_color=farbe, fill_opacity=0.5)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Drehsymmetrie")
        X = 3.2
        M = V(-3.6, 0.3)
        geist = vieleck(M, 3, 1.8, GRAU).set_fill(opacity=0).set_stroke(GRAU, 3)
        d = vieleck(M, 3, 1.8, BLAU)
        mark = Dot(d.get_vertices()[0], radius=0.11, color=ROT)
        d_grp = VGroup(d, mark)
        z = punkt(M, TINTE, 0.08)

        # 1
        self.schritt("Wir drehen das Dreieck um seine Mitte. Die graue Linie zeigt, wo es am Anfang war.")
        self.play(FadeIn(geist), FadeIn(d_grp), FadeIn(z))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Nach 120° deckt es sich schon wieder genau mit dem Anfang!")
        self.play(Rotate(d_grp, -2 * PI / 3, about_point=M), run_time=2.0)
        w = formel(r"120^\circ", 44, color=ROT).move_to(V(X, 1.8))
        self.play(Write(w))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Bei einer ganzen Drehung (360°) deckt es sich 3-mal.")
        self.play(Rotate(d_grp, -2 * PI / 3, about_point=M), run_time=1.5)
        self.play(Rotate(d_grp, -2 * PI / 3, about_point=M), run_time=1.5)
        r1 = formel(r"360^\circ : 3 = 120^\circ", 44).move_to(V(X, 1.8))
        self.play(ReplacementTransform(w, r1))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 3: Beim Quadrat sind es 4 Deckungen. Kleinster Drehwinkel: 360° : 4 = 90°.")
        self.play(FadeOut(VGroup(geist, d_grp)))
        geist2 = vieleck(M, 4, 1.7, GRAU, PI / 4).set_fill(opacity=0).set_stroke(GRAU, 3)
        q = vieleck(M, 4, 1.7, GELB, PI / 4)
        mark2 = Dot(q.get_vertices()[0], radius=0.11, color=ROT)
        q_grp = VGroup(q, mark2)
        self.play(FadeIn(geist2), FadeIn(q_grp))
        self.play(Rotate(q_grp, -PI / 2, about_point=M), run_time=1.6)
        r2 = formel(r"360^\circ : 4 = 90^\circ", 44).move_to(V(X, 0.9))
        self.play(Write(r2))
        self.pause(2.5)

        # 5
        self.schritt("Ein Spezialfall: Deckt sich eine Figur nach 180°, heisst sie punktsymmetrisch.")
        self.play(FadeOut(VGroup(geist2, q_grp)))
        pts = [V(-1.6, -0.8), V(0.8, -0.8), V(1.6, 0.8), V(-0.8, 0.8)]
        geist3 = Polygon(*[M + p for p in pts], color=GRAU, stroke_width=3)
        p = Polygon(*[M + p for p in pts], color=TINTE, stroke_width=4, fill_color=GRUEN, fill_opacity=0.5)
        mark3 = Dot(M + pts[0], radius=0.11, color=ROT)
        p_grp = VGroup(p, mark3)
        self.play(FadeIn(geist3), FadeIn(p_grp))
        self.play(Rotate(p_grp, PI, about_point=M), run_time=2.0)
        r3 = formel(r"360^\circ : 2 = 180^\circ", 44).move_to(V(X, 0.0))
        self.play(Write(r3))
        self.pause(2.5)

        # 6
        m = Text("Kleinster Drehwinkel\n= 360° : Anzahl Deckungen", font_size=28).move_to(V(X, -1.6))
        self.schritt("Merke: Kleinster Drehwinkel = 360° geteilt durch die Anzahl Deckungen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
