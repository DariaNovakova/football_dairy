# PLAN — pořadí stavby
> Každý krok končí něčím, co funguje od začátku do konce, a nemusí se po dalším kroku předělávat.

1. **Kostra + baseline.** Docker Compose (Postgres + Django), `shared/` (enumy, katalog metrik), `core` + `metrics`, seed obou baseline aktivit (26. a 28. 11.), stránka Deník s KPI kartami.
   *Ověření:* v prohlížeči vidím 26,6 km/h, 35 % levá, 65,9 km/h, 2 aktivity; test seedu.
2. **Ruční zadání a opravy** (formulář aktivity a metrik, audit oprav, zápis do deníku).
   *Ověření:* zadám aktivitu z telefonu, oprava se objeví v historii.
3. **Import PDF Activity Reportu** (pdfplumber, revize, duplicity, uložení původního souboru).
   *Ověření:* nahraju PDF z 26. 11. → hodnoty sedí s ručně zadanými, druhé nahrání = duplikát.
4. **Výkon + Porovnání** (grafy Physical/Technical/Agility, filtry času a typu, banner srovnatelnosti).
   *Ověření:* porovnání 26. 11. vs 28. 11. ukáže „Nesrovnatelné“ s vysvětlením.
5. **Zátěž & regenerace** (wellness, bolest, týdenní přehled).
6. **Zápasy** (pozice po úsecích, statistiky, křídlo vs. útok).
7. **Atletika** (disciplíny, výsledky, PB).
8. **Video + Fotbalové myšlení** (anotace, evidence, vazba hodnocení na klipy).
9. **Screenshot OCR** a případně IMAP stahování PDF.
10. **Rozvoj** (cíle navázané na metriky) a doladění dashboardu.

Proč toto pořadí: aktivita + metriky jsou páteř, na které stojí vše ostatní; ruční zadání přijde před PDF, aby import měl kam ukládat a s čím se porovnat; grafy až když jsou reálná data.
