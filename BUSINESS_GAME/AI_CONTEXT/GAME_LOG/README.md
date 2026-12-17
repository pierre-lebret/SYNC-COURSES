# Game log — how to use it

Purpose: give the AI the current state of the game and the rules announced during it. The manual stops at period 0; everything after that lives here.

## Files

| File | Content | When to fill it |
|---|---|---|
| `RULE_UPDATES.md` | Every rule, price or parameter announced during the game that adds to or replaces the manual | As soon as it is announced (memo, message, conference, animator) |
| One file per round: `DE1.md`, `DE2.md`, `P1.md` … `P8.md` | Memo of the period, decisions entered, results received | Copy `PERIOD_TEMPLATE.md` at the start of each round |
| `PROFESSOR_ADVICE.md` | Advice given by the professor, original wording of the team's notes, with a reading and the facts it refers to | As soon as new advice is noted. It is advice, not a rule |

Existing on 16 December 2026, 23:19. **Test phase** (filed in `../../JOUR_1_TEST/`): `DE1.md` and `DE2.md`. **Real game**: `P1.md` (documents of Quarter 1; the 82 lines of the decisions entered; the results: export of the game and the four result pages), `P2.md` (documents of Quarter 2; the decision set prepared for D2, version of 23:10; results to come) and `P3.md` (documents of Quarter 3, in French, received in advance; decisions and results to come). `RULE_UPDATES.md` rows U01 to U67 (U18 to U32 and U58 were observed in the test rounds), `PROFESSOR_ADVICE.md` items A0 to A10, R1 and N1 to N23. The state of the game and the choices of the team are summed up in `../../ETAT_ACTUEL.md`.

## Rules

- Paste the original wording of memos and messages. Do not summarize a rule: a summary loses the conditions.
- Enter numbers as displayed, with their unit. K€ on the screens is written KE.
- Use the decision numbers of the decision sheet (`../01_DECISIONS.md`).
- Note the source and the time of each piece of information (memo of period N, message box, conference name, animator).
- If a new rule contradicts the manual, record it in `RULE_UPDATES.md` with the manual reference it replaces. Rules in `RULE_UPDATES.md` take precedence over every other sheet.
- The decisions and the results of a real round are copied from the exports of the game, saved by the team as `DECISION/<period>/DECISION_<period>_OFFICIAL.XLS` and `RESULTAT/<period>/RESULTAT_<period>_OFFICIAL.XLS` (UTF-16 tab-separated text). Copy every line: 82 for the decisions, 72 for the results on 16 December. The result pages are saved by the team as `RESULTAT/<period>/RESULTAT_<period>_COMPLET.pdf` (4 pages for period 1): transcribe every table in the round's file, as in `P1.md` section 4.2.
- Result screens can be pasted as text or exported from the game ("Special editions" gives Excel files DEC_Fi.xls and RES_Fi.xls [§6.5.4 p.71]); if an export is saved in this folder, name the file in the round's log.
