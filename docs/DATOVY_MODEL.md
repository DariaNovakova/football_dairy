# Datový model — Football Diary (`football_dairy`) (sekce 13)
> Návrh 7. 12. 2026, PostgreSQL, schéma `football_dairy`, všechny tabulky snake_case. Čeká na „ok“.

## Principy
1. **Aktivita je páteř deníku.** Každé číslo visí na aktivitě (datum, typ, délka, zdroj, podmínky, poznámka).
2. **Metriky v dlouhém formátu** (`activity_metric`), ne široká tabulka. Nová metrika Playermakeru = nový řádek v katalogu, ne migrace sloupců.
3. **Původní hodnota zůstává navždy.** Ukládáme `value_raw` (text tak, jak byl ve zdroji), `unit_raw`, normalizované `value_num`, a každá oprava jde do auditu.
4. **Každý import má otisk souboru** (SHA-256) a odkaz na původní soubor → kontrola duplicit a dohledatelnost.
5. **Odvozené hodnoty jsou označené** (`is_derived`), např. Work Rate dopočítaný z distance/duration, když ho zdroj neuvádí.
6. **Srovnatelnost je data, ne domněnka:** typ aktivity + příznaky (`contains_goalkeeping`, formát, hřiště) řídí, zda porovnání je „rovnocenné“, „orientační“ nebo „nesrovnatelné“.

## ER přehled
```mermaid
erDiagram
  player ||--o{ club_period : "hrál za"
  player ||--o{ activity : "deník"
  season ||--o{ activity : ""
  club_period ||--o{ activity : "kontext"
  import_batch ||--o{ activity : "zdroj"
  import_batch ||--o{ source_file : ""
  activity ||--o{ activity_metric : ""
  metric_definition ||--o{ activity_metric : ""
  activity_metric ||--o{ metric_correction : "audit"
  activity ||--o| match : ""
  match ||--o{ match_position_spell : ""
  match ||--o{ match_stat : ""
  match ||--o{ video : ""
  video ||--o{ video_annotation : ""
  fi_assessment ||--o{ fi_rating : ""
  fi_criterion ||--o{ fi_rating : ""
  video_annotation ||--o{ fi_rating : "důkaz"
  activity ||--o| athletics_result : ""
  athletics_discipline ||--o{ athletics_result : ""
  player ||--o{ wellness_entry : ""
  player ||--o{ pain_note : ""
  player ||--o{ goal : ""
  player ||--o{ journal_entry : ""
```

## Tabulky

### Hráč a kontext
```sql
player(id, first_name, last_name, birth_year, dominant_foot['right'], jersey_number[17], note)
season(id, label['2026/27'], date_from, date_to)
club_period(id, player_id, club, sport['football'|'athletics'], team_category['U14'],
            competition['2. česká liga žáků U14 – sk. B'], level_note,
            format['7v7'|'9v9'|'11v11'|NULL], pitch_note, ball_size, date_from, date_to, note)
```
`club_period` drží kontext, bez kterého nejdou srovnávat sezony (FK Spoje Praha 7v7 vs. Slavoj 11v11).
Historické souhrny (20 zápasů / 1 402 min / 48 gólů) se ukládají jako `season_summary(club_period_id, matches, minutes, goals, assists, source)`.

### Aktivita (řádek deníku)
```sql
activity(
  id, player_id, season_id, club_period_id NULL,
  date, start_time NULL, duration_min,
  activity_type  -- team_training | individual_training | friendly_play | match |
                 -- goalkeeper_activity | athletics_training | athletics_competition | recovery
  sub_type NULL           -- např. 'Technical Training' z reportu
  report_position NULL    -- pozice z reportu Playermakeru ('Left Winger')
  contains_goalkeeping bool, -- 28. 11.: část v brance
  surface NULL, weather NULL, conditions_note NULL,
  rpe_label NULL ('Somewhat hard'), rpe_cr10 NULL (0–10),
  source_note NULL,         -- odkud data jsou, dokud není importér (krok 3)
  note, created_at, import_batch_id NULL)  -- import_batch_id přibude v kroku 3
```

### Metriky
```sql
metric_definition(code PK, source_system['playermaker'], original_name, unit, category
                  ['technical'|'physical'|'agility'|'performance'], foot['L'|'R'|NULL],
                  definition_text, definition_url, display_order)
activity_metric(id, activity_id, metric_code, value_num, value_raw, unit_raw,
                is_derived bool, derivation_note, import_batch_id, UNIQUE(activity_id, metric_code))
metric_correction(id, activity_id, metric_code, old_value_num NULL, old_value_raw, new_value_num NULL, new_value_raw,
                  reason, corrected_by, corrected_at)  -- vázané na aktivitu, aby audit přežil i smazání hodnoty
```
Katalog (výchozí): `ball_touches`, `touches_left`, `touches_right`, `touch_pct_left`, `touch_pct_right`,
`releases`, `releases_left`, `releases_right`, `kicking_power_left`, `kicking_power_right`,
`total_distance`, `sprint_distance`, `top_speed`, `sprints`, `acc_dec`, `work_rate`,
`turns_left`, `turns_right`, `turns_back`, `turns_intense`, `turn_entry_speed_avg`, `turn_exit_speed_avg`.
**Rozdíl mezi nohama** se neukládá, počítá ho `analytics` (vždy z uložených hodnot).

### Import
```sql
import_batch(id, source_type['pdf_report'|'screenshot'|'manual'|'csv'|'api'],
             parser_name, parser_version, status['draft'|'needs_review'|'committed'|'rejected'|'duplicate'],
             duplicate_of_activity_id NULL, created_at, committed_at, note)
source_file(id, import_batch_id, path, original_name, mime, sha256 UNIQUE, received_via['email'|'upload'])
import_field(id, import_batch_id, metric_code NULL, field_name, extracted_raw, confidence, accepted_value, edited bool)
```
Kontrola duplicit: stejný `sha256` = stejný soubor; jinak shoda datum + délka ±2 min + Ball Touches → „pravděpodobný duplikát“, rozhodne člověk.

### Zápasy
```sql
match(activity_id PK/FK, opponent, competition, home_away, goals_for, goals_against,
      minutes_played, started bool, veo_url NULL)
match_position_spell(id, match_id, position['left_winger'|'right_winger'|'striker'|'second_striker'|'other'],
                     minute_from, minute_to)
match_stat(id, match_id, spell_id NULL, stat_code, value, source['manual'|'video'|'coach'], note)
```
`stat_code`: goals, assists, shots, shots_on_target, dribbles_successful, key_passes, duels_won,
ball_recoveries, defensive_returns. Vazba na `spell` dovolí oddělit výkon na křídle a v útoku.

### Video
```sql
video(id, match_id NULL, activity_id NULL, provider['veo'|'youtube'|'file'], url, file_path, kind
      ['full_match'|'highlight'|'clip'], player_jersey[17], note)
video_annotation(id, video_id, t_start_s, t_end_s, category -- 10 kategorií ze zadání
      , action_type['goal'|'assist'|'dribble'|'defensive_return'|...],
      evidence['observed'|'estimated'|'player_not_identifiable'],
      rating_decision 1–5 NULL, rating_off_ball 1–5 NULL, rating_technique 1–5 NULL,
      author['parent'|'coach'|'ai'], note)
```

### Fotbalové myšlení
```sql
fi_criterion(code, question_cs, area) -- „Kontroluje prostor před převzetím?“ …
fi_assessment(id, date, assessor['parent'|'coach'|'sebastian'], context_activity_id NULL, note)
fi_rating(id, assessment_id, criterion_code, frequency['rarely'|'sometimes'|'often'|'not_observed'],
          evidence_annotation_id NULL, note)
```
Škála četnosti místo bodů: popisuje, co je vidět, nehodnotí dítě číslem.

### Atletika
```sql
athletics_discipline(code, name_cs, unit['s'|'m'|'points'], better['lower'|'higher'], indoor bool)
athletics_result(id, activity_id, discipline_code, value, value_raw, wind_ms NULL,
                 competition, round, placement, field_size NULL, note)
-- view athletics_pb: nejlepší výsledek k datu pro každou disciplínu (běh PB v čase)
```

### Zátěž a regenerace
```sql
wellness_entry(id, player_id, date UNIQUE, sleep_hours, sleep_quality 1–5, fatigue 1–5,
               soreness 1–5, mood 1–5 NULL, note)
pain_note(id, player_id, date_from, date_to NULL, body_area, description, consulted_professional bool)
-- view weekly_load: dny s aktivitou, minuty, sRPE = duration × rpe_cr10 (jen informativně), dny volna
```

### Rozvoj a deník
```sql
goal(id, player_id, area, title, description, start_date, review_date, status, linked_metric_code NULL)
journal_entry(id, player_id, date, author_id → auth_user, author_role, activity_id NULL, text, created_at)
```

### Uživatelé
```sql
player_access(id, user_id → auth_user, player_id, role['parent'|'player'|'coach'])  -- hráč: čtení všeho + vlastní journal_entry (a wellness); rodič: vše
```
