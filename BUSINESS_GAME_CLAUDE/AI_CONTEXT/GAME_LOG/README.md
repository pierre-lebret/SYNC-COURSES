# Game log — how to use it

Purpose: give the AI the current state of the game and the rules announced during it. The manual stops at period 0; everything after that lives here.

## Files

| File | Content | When to fill it |
|---|---|---|
| `RULE_UPDATES.md` | Every rule, price or parameter announced during the game that adds to or replaces the manual | As soon as it is announced (memo, message, conference, animator) |
| One file per round: `DE1.md`, `DE2.md`, `P1.md` … `P8.md` | Memo of the period, decisions entered, results received | Copy `PERIOD_TEMPLATE.md` at the start of each round |

## Rules

- Paste the original wording of memos and messages. Do not summarize a rule: a summary loses the conditions.
- Enter numbers as displayed, with their unit. K€ on the screens is written KE.
- Use the decision numbers of the decision sheet (`../01_DECISIONS.md`).
- Note the source and the time of each piece of information (memo of period N, message box, conference name, animator).
- If a new rule contradicts the manual, record it in `RULE_UPDATES.md` with the manual reference it replaces. Rules in `RULE_UPDATES.md` take precedence over every other sheet.
- Result screens can be pasted as text or exported from the game ("Special editions" gives Excel files DEC_Fi.xls and RES_Fi.xls [§6.5.4 p.71]); if an export is saved in this folder, name the file in the round's log.
