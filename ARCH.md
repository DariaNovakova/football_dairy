# ARCH — Football Diary (`football_dairy`)
> Aktualizováno: 7. 12. 2026 po: krok 2 (přihlášení, ruční zadání, opravy, deníkové zápisy)
> Agent: přečti před jakoukoli úpravou. Po úpravě aktualizuj.

## Co to je
Football Diary: osobní dlouhodobý fotbalový deník Sebastiana (fotbal FK Slavoj Vyšehrad U14 + atletika SK Jeseniova).
Spojuje Playermaker data, zápasy, video, ruční hodnocení fotbalového myšlení, atletiku a zátěž.
Ukazuje vývoj v čase vůči jeho vlastní historii, ne známkování jednotlivých výkonů.
Responzivní web (desktop i mobil). Uživatelé: rodič a hráč (dva účty, hráč vidí vše a píše vlastní reflexe; opravy dat a import dělá rodič).

## Stack (rozhodnutí Dari, 7. 12. 2026: PostgreSQL + Python + webový dashboard)
- **PostgreSQL 16** – jediná databáze, schéma `football_dairy`, tabulky v snake_case.
- **Python 3.12 + Django 5** – ORM a migrace, přihlášení, admin jako záložní editor dat a oprav.
- **Django šablony + vlastní CSS** (`web/static/web/diary.css`, bez build kroku a bez CDN); HTMX + Alpine.js přibudou s formuláři v kroku 2.
- **Apache ECharts** – grafy (časové řady, porovnání, radar jen pro vlastní historii).
- **pdfplumber** – čtení PDF Activity Reportů Playermakeru. **Tesseract OCR** – screenshoty (záloha).
- **Docker Compose** – zatím jen lokální běh na počítači Dari (db + web). Server později, pokud bude potřeba.
- Testy: pytest + pytest-django.

## Stav
Hotovo: krok 1 (shared, core, metrics, analytics/overview, web/Deník) a krok 2 (role a přihlášení, ruční zadání a opravy s auditem, development/zápisy). Ostatní moduly jsou zatím jen v návrhu.

Přístup: vše za přihlášením (`LoginRequiredMiddleware`). Rodič (`PlayerAccess.role=parent`) spravuje data; hráč čte vše a píše vlastní zápisy. Účty: `manage.py create_account <jméno> --role parent|player`.

## Mapa složek
```
football_dairy/
  config/            nastavení Django, URL, schéma DB
  shared/            konstanty, číselníky (typy aktivit, pozice), katalog metrik, jednotky, barvy, texty UI
  core/              hráč, kluby a období, sezony, aktivity (společný „řádek deníku“)
  metrics/           definice metrik + naměřené hodnoty + historie oprav
  importer/          PDF / screenshot / ruční / (budoucí CSV, API) → návrh hodnot → revize → uložení
  analytics/         čisté výpočty: trendy, agregace, porovnání, pravidla srovnatelnosti
  matches/           zápasy, minuty po pozicích, zápasové statistiky
  video/             videa (Veo odkazy / soubory), časové značky, anotace
  intelligence/      fotbalové myšlení: kritéria, ruční hodnocení, vazba na video důkazy
  athletics/         disciplíny, závody, výsledky, osobní rekordy
  load/              zátěž a regenerace: wellness, bolest/zranění, týdenní přehled
  development/       cíle rozvoje, deníkové zápisy, reflexe Sebastiana
  web/               šablony, stránky, dashboard (jen čte přes služby modulů)
  tests/             testy po modulech + vzorová data (baseline 26. a 28. 11. 2026)
```

## Moduly
| Modul | Dělá | Vstup | Výstup |
|---|---|---|---|
| shared | jeden zdroj číselníků a katalogu metrik | – | enumy, `METRIC_CATALOG`, jednotky, barvy |
| core | aktivity jako páteř deníku, role | formuláře, importer | `Activity` + kontext; `PlayerAccess`, `core/access.py` (role, `parent_required`) |
| metrics | hodnoty metrik s původním názvem a jednotkou | importer, ruční zadání (`metrics/forms.py`) | `ActivityMetric`; `metrics/services.py` (diff, validace jednotky, `MetricCorrection` audit) |
| importer | rozpoznání zdroje, extrakce, kontrola duplicit, revize | soubor / formulář | `ImportBatch` (stav draft→reviewed→committed) |
| analytics | výpočty bez zápisu do DB | dotazy na core/metrics/load/athletics | řady pro grafy, porovnání s příznakem srovnatelnosti |
| matches | zápasový kontext k aktivitě typu Match | formulář, video anotace | `Match`, `MatchPositionSpell`, `MatchStat` |
| video | video a časové značky | URL / soubor | `Video`, `VideoAnnotation` (pozorováno / odhad / neidentifikováno) |
| intelligence | ruční hodnocení dovedností, které senzor neměří | formulář, odkazy na anotace | `FIAssessment`, `FIRating` |
| athletics | atletické výsledky a PB | formulář | `AthleticsResult`, pohled na PB |
| load | zátěž a regenerace | wellness formulář, aktivity | týdenní přehled, upozornění (nikdy doporučení k zátěži) |
| development | deník (cíle v kroku 10) | formulář | `JournalEntry` (autor + role, volitelně k aktivitě) |
| web | zobrazení | služby modulů | HTML stránky |

## Vazby
```mermaid
graph TD
  web --> analytics
  web --> importer
  web --> core & matches & video & intelligence & athletics & load & development
  importer --> core
  importer --> metrics
  analytics --> core & metrics & development & load & athletics & matches
  metrics --> core
  matches --> core
  video --> matches
  intelligence --> video
  load --> core
  athletics --> core
  development --> core
  core & metrics & importer & analytics & matches & video & intelligence & athletics & load & development --> shared
```
Žádný modul nevolá `web`. `analytics` nic nezapisuje. Žádné kruhové vazby.

## Jedna pravda
| Co | Kde žije |
|---|---|
| Typy aktivit, pozice, role, kategorie video analýzy | `shared/enums.py` |
| Katalog metrik Playermakeru (původní název, jednotka, kategorie, strana nohy) | `shared/metric_catalog.py` → seed do `metric_definition` |
| Pravidla srovnatelnosti aktivit | `shared/comparability.py` (krok 4) |
| Převod RPE štítků Playermakeru na CR-10 | `shared/rpe.py` |
| Barvy a design tokeny | `shared/design_tokens.py` → CSS proměnné přes `web/context_processors.py` |
| Texty UI (čeština) | `shared/texts.py` |
| Atletické disciplíny a jednotky (čas/délka, nižší/vyšší = lepší) | `shared/athletics_disciplines.py` (krok 7) |
| Baseline data (profil, 26. a 28. 11. 2026) | `metrics/seed/baseline.py` (nahrává `manage.py seed_baseline`) |
| Schéma DB `football_dairy` | `config/settings.py` `DB_SCHEMA` + `config/db_schema.py` |

## Jak přidat nové
- Nová metrika Playermakeru → řádek v `shared/metric_catalog.py` + migrace seedu. Žádná nová kolona v DB.
- Nový zdroj importu (CSV, API) → nový parser v `importer/parsers/`, který vrací stejný `ParsedActivity`. Revize a ukládání zůstávají.
- Nový graf → funkce v `analytics/`, šablona ve `web/`. Výpočet nikdy v šabloně.
- Hodnota potřebná pro dva moduly → `shared/`.

## Zakázáno (a proč)
- Přepsat nebo smazat uloženou hodnotu bez auditu (vždy přes `metrics/services.apply_changes`) — ztratí se, co reálně řekl zdroj.
- Převádět jednotky při zadání (7100 m do km) — formulář jinou jednotku odmítne, uživatel přepíše ze zdroje.
- Přejmenovat metriku Playermakeru nebo měnit jednotku — Kicking Power by se začal plést s rychlostí míče.
- Srovnávat aktivity různých typů bez viditelného upozornění — Friendly Play s brankou ≠ týmový trénink.
- Automaticky vyvozovat fotbalové myšlení z dotyků, kroků nebo běhu — senzor to neměří.
- Doporučovat další intenzivní trénink při vysoké zátěži nebo bolesti; prezentovat výpočty jako diagnózu.
- Souhrnné „skóre hráče“ nebo žebříček — aplikace je deník, ne hodnocení.
- Výpočty v šablonách nebo zkopírované konstanty mimo `shared/` — kopie se rozjedou.

## Strážci
| Kontrola | Co chytá | Jak spustit |
|---|---|---|
| pylint duplicate-code | duplicitní kód mezi moduly (8+ řádků) | `make guard-dup` |
| `scripts/check_shared.py` | název metriky nebo barvu (hex) mimo `shared/` | `make guard-shared` |
| `scripts/check_length.py` | soubor nad 300 řádků | `make guard-len` |
| pytest | test každého modulu, vč. importu baseline PDF | `make test` |
| `make guard` | všechno výše, zastaví nasazení | `make guard` |

## Deník změn
### 7. 12. 2026 — krok 2: přihlášení a role, ruční zadání aktivit a metrik (česká čárka, kontrola jednotky), opravy s povinným důvodem a historií, seznam a detail aktivit, deníkové zápisy na časové ose; 28 testů
### 7. 12. 2026 — krok 1: Docker Compose + Postgres (schéma football_dairy), Django, shared/, core, metrics, seed baseline, stránka Deník, strážci, 20 testů
### 7. 12. 2026 — první návrh architektury, datového modelu, UX a plánu (bez kódu)
