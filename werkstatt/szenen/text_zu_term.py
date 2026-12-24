from matheo_stil import *

META = {
    "id": "text-zu-term",
    "titel": "Vom Text zum Term – Wörter in Rechenzeichen übersetzen",
    "lernziele": ["M1K8-8a-1"],
    "uebungen": ["2b-sachterm", "2a-wortterm"],
    "kernidee": "Für eine unbekannte Zahl schreibt man eine Variable, z. B. x. Dann übersetzt man die Wörter: "
                "«mehr» heisst plus, «weniger» minus, «doppelt so viel» mal 2.",
    "merksatz": "Unbekannt → x. «mehr» = +, «weniger» = −, «doppelt» = · 2.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Vom Text zum Term")
        X = 2.6

        # 1
        self.schritt("Ein Heft kostet x Franken. Den Preis kennen wir nicht – darum schreiben wir x.")
        h = kasten(-4.8, 1.6, 1.4, 1.0, GELB, 0.5)
        self.play(FadeIn(h), FadeIn(Text("Heft", font_size=24).move_to(h)))
        t1 = formel("x", 48).move_to(V(X - 2.0, 1.6))
        self.play(Write(t1))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Ein Buch kostet 3 Franken mehr. «Mehr» heisst plus.")
        b = kasten(-4.8, 0.2, 1.4, 1.0, BLAU, 0.5)
        self.play(FadeIn(b), FadeIn(Text("Buch", font_size=24).move_to(b)))
        t2 = formel("x + 3", 48, color=BLAU).move_to(V(X - 1.6, 0.2))
        self.play(Write(t2))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Der Rucksack kostet doppelt so viel wie das Buch: mal 2, mit Klammer!")
        r = kasten(-4.8, -1.2, 1.4, 1.0, GRUEN, 0.5)
        self.play(FadeIn(r), FadeIn(Text("Rucksack", font_size=22).move_to(r)))
        t3 = formel(r"2 \cdot (x + 3)", 48, color=GRUEN).move_to(V(X - 1.0, -1.2))
        self.play(Write(t3))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 3: Ist das Heft 4 Fr. teuer, setzen wir x = 4 ein: Der Rucksack kostet 14 Fr.")
        e = formel(r"2 \cdot (4 + 3) = 14", 44, color=ROT).move_to(V(X + 2.35, -1.2))
        self.play(Write(e))
        self.pause(2.5)

        # 5
        m = Text("unbekannt → x\n«mehr» = +\n«weniger» = −\n«doppelt» = · 2", font_size=28).move_to(V(X + 1.9, 0.9))
        self.schritt("Merke: Unbekanntes heisst x. «Mehr» ist plus, «weniger» ist minus, «doppelt» ist mal 2.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
