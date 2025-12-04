Popis

GUI aplikácia generuje N celých čísel v rozsahu 0–1000 so zadaným krokom S, zobrazí minimum, maximum, rozdiel a vykreslí graf hodnot.

Požiadavky

Python 3.8+

Knižnice: tkinter, matplotlib, numpy


GUI prvky

Vstupy:

N — počet generovaných čísel.

S — krok (čísla budú násobky hodnoty S v rozsahu 0–1000).

Tlačidlo:

Generovať — spustí generovanie a vykreslenie grafu.

Tri štítky:

Min

Max

Rozdiel (Max - Min)

Logika generovania

Vytvorí sa množina povolených hodnôt {0, S, 2S, ..., kS}, kde kS ≤ 1000.

Náhodne sa vyberie N hodnôt (s opakovaním).

Vypočíta sa minimum, maximum a rozdiel.

Vykreslí sa čiarový graf s indexmi 1..N.
