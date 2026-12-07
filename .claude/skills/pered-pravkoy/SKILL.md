---
name: pered-pravkoy
description: Povinně před jakoukoli úpravou kódu tohoto projektu — funkce, oprava, refaktoring. Otázky před kódem a nástrahy projektu.
---

# Před úpravou — odpověz po řádku, PŘED kódem

1. Které moduly úprava zasáhne a kdo další tento kód volá? (podle ARCH.md)
2. Nevznikne kopie kódu nebo hodnoty? Společné jen v shared/. Spusť strážce kopií.
3. Nerozbije to, co už funguje? Čím přesně to ověřím?
4. Je to teď podle PLAN.md na řadě? Nebude se to předělávat po dalším kroku?
5. Ověřil jsem výsledek na skutečných datech (baseline 26. a 28. 11.) a očima, ne úvahou?
6. Nemění úprava původní název nebo jednotku metriky Playermakeru? Nesrovnává nesrovnatelné aktivity bez upozornění?

Špatná odpověď na kteroukoli otázku → nejdřív změň záměr, pak piš kód.

## Pravidla majitelky
- Pojetí: dlouhodobý sportovní deník, ne nástroj na neustálé hodnocení výkonu.
- Priorita: import Playermaker reportů a dlouhodobé sledování změn, ne množství grafů.
- Stack: PostgreSQL + Python + moderní webový dashboard.

## Nástrahy projektu
| Co se stalo | Jak na to nešlápnout |
|---|---|
| 28. 11. Friendly Play: část v brance, žádný Work Rate | Typ aktivity + `contains_goalkeeping`; chybějící metrika = NULL, dopočet jen s `is_derived` |
