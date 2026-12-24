from matheo_stil import *

META = {
    "id": "diophantische-gleichung",
    "titel": "Diophantische Gleichungen – nur ganze Lösungen",
    "lernziele": ["M3K7-7a-7"],
    "uebungen": ["m3-7a-ganzzahl"],
    "kernidee": "Bei diophantischen Gleichungen sind nur ganze Zahlen als Lösung erlaubt, z. B. Anzahlen von Münzen. "
                "Man probiert systematisch: eine Variable Schritt für Schritt erhöhen und prüfen, ob die andere ganz wird.",
    "merksatz": "Nur ganze Zahlen: eine Variable durchprobieren, die andere prüfen.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Diophantische Gleichungen")
        X = 3.3

        # 1
        self.schritt("Mit 2-Fr.- und 5-Fr.-Stücken sollen genau 23 Fr. bezahlt werden. Wie?")
        f = formel(r"2x + 5y = 23", 54, color=BLAU).move_to(V(-3.0, 2.0))
        self.play(Write(f))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Nur ganze Münzen sind möglich. Wir probieren y = 0, 1, 2, … durch.")
        zeilen = [("0", "23 : 2 = 11.5", False), ("1", "18 : 2 = 9", True), ("2", "13 : 2 = 6.5", False),
                  ("3", "8 : 2 = 4", True), ("4", "3 : 2 = 1.5", False)]
        kopf = VGroup(formel("y", 34, color=GRAU).move_to(V(-4.7, 1.0)),
                      formel(r"x = (23 - 5y) : 2", 34, color=GRAU).move_to(V(-2.6, 1.0)))
        self.play(FadeIn(kopf))
        rows = VGroup()
        for i, (y, x, ok) in enumerate(zeilen):
            r = VGroup(formel(y, 34).move_to(V(-4.7, 0.4 - 0.55 * i)),
                       formel(x, 34, color=(GRUEN if ok else GRAU)).move_to(V(-2.6, 0.4 - 0.55 * i)))
            rows.add(r)
        # 3
        self.schritt("Schritt 2: Für jedes y rechnen: Ist x eine ganze Zahl?")
        for r in rows:
            self.play(FadeIn(r), run_time=0.6)
        self.pause(1.0)

        # 4
        self.schritt("Schritt 3: Zwei Lösungen: 9 Zweier und 1 Fünfer, oder 4 Zweier und 3 Fünfer.")
        self.play(Circumscribe(rows[1], color=GRUEN), Circumscribe(rows[3], color=GRUEN))
        l = formel(r"(9|1) \quad (4|3)", 46, color=GRUEN).move_to(V(X, 1.4))
        self.play(Write(l))
        self.pause(2.0)

        # 5
        m = Text("eine Variable durchprobieren,\ndie andere muss ganz sein", font_size=26).move_to(V(X, -0.6))
        self.schritt("Merke: Systematisch probieren – nur ganze Zahlen zählen als Lösung.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
