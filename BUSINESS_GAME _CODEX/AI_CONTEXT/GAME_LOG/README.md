# Game log — how to use it

Purpose: give the AI the current state of the game and the rules announced during it. The manual stops at period 0; everything after that lives here.

## Files

| File | Content | When to fill it |
|---|---|---|
| `RULE_UPDATES.md` | Every rule, price or parameter announced during the game that adds to or replaces the manual | As soon as it is announced (memo, message, conference, animator) |
| One file per round: `DE1.md`, `DE2.md`, `P1.md` … `P8.md` | Memo of the period, decisions entered, results received | Copy `PERIOD_TEMPLATE.md` at the start of each round |
| `PROFESSOR_ADVICE.md` | Advice given by the professor, original wording of the team's notes, with a reading and the facts it refers to | As soon as new advice is noted. It is advice, not a rule |

Existing on 16 December 2026, 19:45: `DE1.md` (test round of period 1: decisions entered and the 11 result pages transcribed), `DE2.md` (test round of period 2: telex of the quarter, decisions reconstructed, the 10 result pages transcribed), `P1.md` (real round D1: full wording of the five documents of Quarter 1 and the decision set prepared; results not received yet), `RULE_UPDATES.md` rows U01 to U33, `PROFESSOR_ADVICE.md` items A0 to A10, R1 and N1 to N10. The state of the game and the choices of the team are summed up in `../../ETAT_ACTUEL.md`.

## Rules

- Paste the original wording of memos and messages. Do not summarize a rule: a summary loses the conditions.
- Enter numbers as displayed, with their unit. K€ on the screens is written KE.
- Use the decision numbers of the decision sheet (`../01_DECISIONS.md`).
- Note the source and the time of each piece of information (memo of period N, message box, conference name, animator).
- If a new rule contradicts the manual, record it in `RULE_UPDATES.md` with the manual reference it replaces. Rules in `RULE_UPDATES.md` take precedence over every other sheet.
- Result screens can be pasted as text or exported from the game ("Special editions" gives Excel files DEC_Fi.xls and RES_Fi.xls [§6.5.4 p.71]); if an export is saved in this folder, name the file in the round's log.
