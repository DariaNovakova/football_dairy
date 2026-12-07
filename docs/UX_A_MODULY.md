# UX/UI a moduly — Football Diary (`football_dairy`)
> Návrh 7. 12. 2026. Čeká na „ok“.

## Pojetí
Aplikace je **sportovní deník**, ne hodnoticí nástroj. Proto:
- Úvodní stránka začíná časovou osou deníku (aktivity, poznámky, zápisy), čísla jsou kontext, ne verdikt.
- Žádné souhrnné skóre hráče, žádné žebříčky, žádná srovnání se spoluhráči.
- Vývoj se ukazuje jen vůči Sebastianově vlastní historii a vždy se štítkem typu aktivity.
- Zelená = posun vůči vlastní historii. Pokles se ukazuje **neutrálně šedě**, ne červeně (u dětí kolísá vše: únava, typ tréninku, růst).
- U každého grafu je jedním řádkem, odkud data jsou a co metrika znamená (definice z Playermakeru).

## Vizuální styl (vychází z Dariina konceptu)
- Tmavě modrá `#0F1C3A` (karty, navigace), bílá `#FFFFFF` / `#F7F8FA` (plocha), zelená `#2E9E6B` (pozitivní vývoj), šedá `#8A93A6` (neutrální), akcent modrá `#6EA8FE` (ikony).
- KPI karty jako v konceptu: ikona, velké číslo, název metriky v originále + jednotka, malý trend (sparkline posledních 5 srovnatelných aktivit).
- Font Inter, čísla tabulárně. Responzivní: telefon po tréninku (rychlé zadání), notebook pro analýzu.

## Navigace
1. **Deník** (úvod) — A. Overview
2. **Aktivity** — seznam, detail, import
3. **Výkon** — B. Physical · C. Technical · D. Agility (záložky, filtr 7 d / 30 d / sezona / vše, filtr typu aktivity)
4. **Porovnání** — E. Training Comparison
5. **Zápasy** — Match Analysis
6. **Video** — přehrávač / odkaz + anotace
7. **Fotbalové myšlení**
8. **Atletika**
9. **Zátěž & regenerace**
10. **Rozvoj** — cíle a reflexe

## Stránky

### 1. Deník (Overview)
- Hlavička: Sebastian Novák · FK Slavoj Vyšehrad U14 · levé křídlo / útok · č. 17 · atletika SK Jeseniova.
- Řada KPI karet: Top Speed (max), Left Foot % (poslední + trend), Kicking Power (max L i R zvlášť), počet aktivit, minuty celkem, Total Distance celkem.
- Karta „Slabší noha“: poměr L/R v čase, jen srovnatelné aktivity zvýrazněné.
- Časová osa: poslední aktivity a zápisy, každá s typem (barevný štítek), délkou, RPE, poznámkou.
- Rychlé akce: + Aktivita · Nahrát PDF · Wellness dnes · Zápis do deníku.

### 2. Aktivity
- Seznam s filtrem typu. Detail aktivity = všechny metriky s původním názvem a jednotkou, zdroj (odkaz na PDF), historie oprav.
- **Import (průvodce):** nahrát soubor → aplikace ukáže vytažené hodnoty vedle náhledu PDF/screenshotu → uživatel potvrdí typ aktivity a opraví chyby → kontrola duplicit → uložit.

### 3. Výkon (Physical / Technical / Agility)
- Physical: Top Speed, Sprint Distance, Total Distance, Sprints, Acc/Dec, Work Rate v čase.
- Technical: Ball Touches, L vs R (absolutně i %), Releases, Kicking Power L/R, rozdíl mezi nohama v čase.
- Agility: Left / Right / Back Turns (skládaný sloupec), Intense Turns, Turn Entry/Exit Speed.
- Body v grafu mají tvar podle typu aktivity; nesrovnatelné typy jsou ve výchozím stavu skryté (přepínač „ukázat vše“).
- Normalizace na minutu (např. dotyky / min) jako volitelný pohled, protože délky aktivit se liší.

### 4. Porovnání
- Výběr 2+ aktivit → tabulka vedle sebe + rozdíly.
- Banner srovnatelnosti: **Rovnocenné** (stejný typ a formát) · **Orientační** (např. různé délky, upravené na minutu) · **Nesrovnatelné** (např. 26. 11. Team Training vs. 28. 11. Friendly Play s brankou) — porovnání se zobrazí, ale s vysvětlením.

### 5. Zápasy
- Formulář zápasu + rozdělení minut po pozicích (Left Winger 0–35', Striker 35–60' …).
- Statistiky vázané na úsek pozice, souhrn „na křídle“ vs. „v útoku“ zvlášť, vždy i na 60 minut hry.

### 6. Video
- Video k zápasu (Veo odkaz, YouTube, soubor). Anotace: čas od–do, kategorie (10 ze zadání), akce, hodnocení rozhodnutí / pohybu bez míče / provedení (1–5, nepovinné), poznámka, autor.
- Každá anotace má povinný údaj **evidence**: pozorováno · odhad · hráč nelze spolehlivě identifikovat.
- AI analýza (později) smí jen navrhnout anotace se stejným rozlišením a vždy čeká na potvrzení.

### 7. Fotbalové myšlení
- Sada otázek ze zadání (kontrola prostoru, sledování obránců, tvorba prostoru, roztahování hry, timing náběhu, zůstat vysoko, návrat, rozhodování pod tlakem, hospodaření s energií).
- Hodnocení četností (zřídka / občas / často / neviděno) s odkazem na videoklipy jako důkaz. Vývoj v čase po čtvrtletích.
- Žádné automatické odvození ze senzorů.

### 8. Atletika
- Výsledky po disciplínách, vývoj PB (schodový graf), závody a umístění. Společná analýza s fotbalem (např. 60 m vs. Top Speed) jen jako vedle sebe zobrazené řady, bez kauzálních závěrů.

### 9. Zátěž & regenerace
- Týdenní kalendář: fotbal / atletika / volno, minuty, RPE, wellness (spánek, únava, bolestivost).
- Přehled: tréninkové dny za týden, objem, intenzita, dny odpočinku.
- Při bolesti nebo vysoké zátěži jen neutrální upozornění „zvaž volno / poraď se s trenérem či lékařem“, nikdy návrh dalšího tréninku. Žádná diagnóza.

### 10. Rozvoj
- Cíle (např. „víc dotyků levou v technickém tréninku“) s vazbou na metriku a datem revize. Zápisy rodiče i Sebastianovy vlastní reflexe.

## Import z Playermakeru (ověřeno 7. 12. 2026 v nápovědě Playermakeru)
| Cesta | Stav pro Sebastianův účet | Použití v aplikaci |
|---|---|---|
| API | Jen balíček **Playermaker 2.0 Elite** | Až pokud Sebastian Elite má a Playermaker zpřístupní přístup; parser je připravený |
| Excel | Jen přes **coaches dashboard** po domluvě s Playermakerem | Parser na CSV/XLSX doplníme, kdyby se dal získat |
| CSV pro jednotlivce | Nápověda ho nezmiňuje | – |
| **PDF Activity Report** (Release v PDF není, potvrzeno Dari) | Ano: v aplikaci Playermaker 2.0 Settings → Privacy and sharing → až 3 e-maily; PDF přijde po nahrání každé session | **Hlavní cesta MVP** — parser PDF |
| Screenshoty + OCR | Vždy možné | Záloha pro metriky, které v PDF nejsou |
| Ruční zadání | Vždy možné | Záloha a opravy |

Volitelné rozšíření později: samostatná e-mailová schránka, kam chodí PDF, a aplikace si je stáhne sama (IMAP). Automatickou synchronizaci s Playermakerem bez potvrzeného API neslibujeme.
