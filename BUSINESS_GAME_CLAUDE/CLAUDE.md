# Mirage Business Game — working rules

This folder supports a team playing "Mirage", a management simulation of a textile firm (EDHEC BBA4, 16-18 December 2026): two test decisions, then eight quarterly decisions, plus a 4-page "Strategic Audit and Planning" document. The reference is a 165-page manual. `AI_CONTEXT/` holds short, sourced fact sheets extracted from it so that the manual does not have to be reloaded.

## Before answering anything about the game

1. Read `AI_CONTEXT/00_START_HERE.md`. It says which sheet answers which kind of question.
2. Read `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`. Rules announced during the game override the manual.
3. Open only the sheet the routing table points to. Open a manual PDF only when the sheet does not answer, and then only the chapter needed, from `BLACKBOARD_CONTENT/MIRAGE_MANUAL_SPLIT/`. Do not load the full manual (`Mirage Manual EN 2026-2027.pdf`, 165 pages) or several chapters at once.

Reading a manual PDF on this machine: read the split file whole, without the `pages` argument (reading a page range needs a PDF renderer that is not installed here). Chapter files have 4 to 17 pages. `09 - Historical record…` has 52 pages, 32 of them images: use the tables of `AI_CONTEXT/DATA/`, which transcribe them. For plain text of given pages, PyMuPDF is installed (`import pymupdf`).

## Rules for answers

- **Cite every rule and every number**: `[§3.4.2.2 p.33]` for the manual, `[screen Stocks, P0, p.133]` for a result screen, or the game log file. Page numbers are those printed on the manual pages.
- **Never invent a rule or a number.** If it is not in the sheets or the manual, say so, and check `AI_CONTEXT/05_KNOWN_ISSUES.md` (section F lists what the manual does not document).
- **Decision numbers come from `AI_CONTEXT/01_DECISIONS.md` only.** The chapter text, Appendix 1 and the index print obsolete numbers.
- **When sources disagree**, apply this order: information received in the game > decision sheet, Appendix 2 and result screens > chapter text and Appendix 3 > Appendix 1 > index. Say which value you retain and that the other exists.
- **Keep three things apart in an answer**: what the manual or a screen states, what you calculate (show inputs and formula), and what is an assumption.
- **The simulation is not reality.** The manual asks players to check how the game models something instead of relying on real-world intuition [Introduction p.5]. Do not fill gaps with real-world accounting, tax or labour rules.
- Keep game vocabulary in English as displayed (decision labels, screen names). Answer in the language the user writes in.
- Periods are written P-3 to P0 for the history and P1 to P8 for the game.

## Rules for the files

- The sheets in `AI_CONTEXT/` contain facts only: no computed indicators, no assessment, no recommendation. Keep them that way. Analysis belongs in the conversation or in the team's own notes.
- `AI_CONTEXT/DATA/history.csv` is the source of the `history_*.md` and `appendix1_*.md` tables. A correction goes in the CSV first; the tables are then regenerated with `AI_CONTEXT/DATA/_tools/gen_history_md.py` and checked with `AI_CONTEXT/DATA/_tools/check_history.py`.
- New information from the game goes in `AI_CONTEXT/GAME_LOG/` (one file per decision round, plus `RULE_UPDATES.md`).
- Do not modify `BLACKBOARD_CONTENT/`.

## Constraint of the assignment

The brief states that the strategic document must be an original work, "not a copy of pre-existing work or a copy and paste of a generative AI prompt", and that "any use of AI must be explicitly documented" [`BLACKBOARD_CONTENT/2026- Strategic Audit and Planning.pdf`, p.2].
