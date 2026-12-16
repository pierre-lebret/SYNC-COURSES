# 06 - RSE : ce qui était prévu, ce qui a été ajouté

16 décembre 2026, avant DE1. Analyse préparée avec Claude (IA), à vérifier par l'équipe. L'usage de l'IA doit être documenté dans le document de 4 pages [Strategic Audit and Planning, p.2].

## Pourquoi c'est important

- **Le brief** cite « the most ESG-friendly products » parmi les positionnements possibles [Strategic Audit and Planning, p.2]. Les professeurs ont insisté sur ce point.
- **Le manuel** fait de la RSE un « key focus » et des « strategic elements influencing the sustainability and image » des entreprises [§3.1 p.27].
- **L'indicateur CSR** mesure l'empreinte carbone, l'eau et l'énergie, les conditions de travail et l'éthique de la chaîne d'approvisionnement. Il est influencé par les décisions « affecting human resources, energy consumption, and supplier relations ». Un bon score améliore l'image et la fidélité des clients [§4.8.5 p.44].
- **Ce que le manuel ne dit pas** : aucune formule pour l'indicateur, aucune valeur sur les écrans P0. Les décisions 87 (Water and Solvent Recycling Budget) et 88 (Budget for Suitable Adjustments) n'ont ni coût ni effet documentés.

## Ce qui était alloué avant la mise à jour

| Document | Budget RSE sur 8 trimestres | Ce qui est financé | Objectif RSE |
|---|---|---|---|
| Stratégie Claude v0.1 | 2,1 M€ : 936 K€ en an 1 (1,66 % du CA), 1 204 K€ en an 2 (1,97 %) | L'emballage recyclé seulement. 87, 88 et 101 à 0 | Aucun, à part 0 grève et 0 licenciement |
| Stratégie Codex | 0 € dans le cas de base | Rien. L'emballage est reporté (« à tester séparément ») | Aucun |
| Brouillon de 4 pages de l'équipe | Environ 3 M€, hors R&D | Emballage dès P1, 87 et 88 à 50 K€ chacun par trimestre, social effort de 0,5 % en P2 | Top 2 en an 1, 1er en an 2 |

Le problème : le document remis aux professeurs promet un rang RSE que la stratégie ne finançait pas. Or le jeu compare les résultats aux objectifs que l'équipe s'est fixés [Introduction p.5].

## Ce qui a été ajouté à la stratégie (charte Claude v0.2, section 4.4)

Coûts calculés sur le scénario central avec le modèle (fonction `csr`).

| Levier | Type | Décision | Règle retenue | Coût |
|---|---|---|---|---|
| Fibre naturelle sur A | Matériaux | 14 | 100 % N, jamais baissé | Aucun : c'est déjà le cas |
| Fibre naturelle sur B-TO | Matériaux | 34 | 60 % N tant qu'il reste du stock B-MR, puis +10 points par trimestre jusqu'à 100 % : 70 en P6, 80 en P7, 90 en P8. Un changement d'exactement 10 points ne déclenche pas de soldes [§3.2.2.3 p.28] | 189 KU de N en plus : 198 K€ de trésorerie, 65 K€ sur le résultat avant impôt |
| Pas d'achat de S | Matériaux | 82, 83 | S est issue du pétrole [§3.2.1 p.27] | Aucun |
| Emballage recyclé | Matériaux | 15, 35 | A-TO dès P1, B-TO dès son lancement, chaque trimestre, sans arrêt-reprise | 2 % des ventes nettes, déjà dans les chiffres de la stratégie |
| Recyclage eau et solvants, aménagements | Gestion | 87, 88 | 50 K€ chacun en DE2 pour lire l'effet. Dès P1, 50 K€ chacun par trimestre si l'animateur précise leur rôle ou si DE2 fait bouger l'indicateur CSR. Sinon 0 | 400 K€ par an avant impôt, 264 K€ après impôt |
| Social effort | Gestion | 101 | 0,5 % de la masse salariale, une seule fois, en P2 au plus tôt, si l'indicateur CSR est affiché. Cumulatif et irréversible [§4.3.2 p.41] | 18 K€ en P2, 23 K€ en P8, 143 K€ sur P2–P8 (207 K€ si les charges sociales s'appliquent) |
| Emploi | Gestion | 94, 95 | Aucun licenciement, salaires suivis | Aucun |
| Chômage technique en P1 | Gestion | 89 | Avec 14 lignes, 41 ouvriers en chômage technique (7,6 %). Le manuel prévient que « significant temporary unemployment is likely to lead to social unrest » [§4.4.1.2 p.41-42]. Une 15e ligne le ramène à 21 ouvriers (3,9 %) | 60 K€ en P1, choix à G0 |

Le social effort devient une exception assumée à la règle « remboursé en 4 trimestres », car son retour (image, fidélité) ne se mesure pas en trésorerie. Il est plafonné à 0,5 %.

## Ce que ça coûte au total

- **Emballage seul** : 2,1 M€ sur 8 trimestres, environ 1,8 % du CA. C'est déjà compté dans les objectifs de la stratégie.
- **Tous les leviers financés au plus tôt** : 3,1 M€ avant impôt, plus 60 K€ avec la 15e ligne.
- **Effet sur le résultat net central** :
  - an 1 : de 1,41 à 1,11 M€ ;
  - an 2 : de 2,72 à 2,35 M€.
- **Conséquence** : les objectifs centraux annoncés (≥ +1,2 M€ et ≥ +2,5 M€) ne tiennent plus. Si on finance tout, il faut annoncer ≥ +1,1 M€ et ≥ +2,3 M€.
- **Trésorerie en P1** : si 87 et 88 sont financés dès P1, le prêt court terme (102) passe à 2 000 K€ (2 100 K€ avec la 15e ligne), pour garder 400 K€ de trésorerie dans le scénario haut.

## Ordre de priorité si la trésorerie ne permet pas tout

1. Emballage recyclé et A à 100 % N : le manuel décrit leur effet sur les ventes.
2. Emploi : aucun licenciement, chômage technique bas.
3. B-TO vers 100 % N, dès que le stock B-MR est vendu.
4. 87 et 88, une fois leur effet connu.
5. Social effort : le seul levier irréversible.

## À trancher en équipe à G0 (mercredi 15h30-17h30)

1. **L'objectif RSE du document de 4 pages** (top 2 puis 1er) : le présenter comme conditionnel à l'affichage de l'indicateur, ou financer 87 et 88 dès P1 et rebaser les objectifs de résultat.
2. **87 et 88 en P1** : selon la réponse de l'animateur ou la lecture de DE2.
3. **La 15e ligne en P1** : 60 K€ pour diviser par deux le chômage technique.
4. **Le social effort de 0,5 % en P2** : seulement si l'indicateur CSR est affiché.

## Questions à poser à l'animateur

- L'indicateur CSR est-il affiché avec les résultats, pour nous et pour les autres entreprises ? Compte-t-il dans la note de performance automatique (50 % de la note) ?
- À quoi servent les décisions 87 et 88 : coût, effet, délai ?
- Quelles décisions font bouger l'indicateur, et avec quel délai ?
- Une fois B-MR fermé (plus de stock, plus de production), quelle qualité saisir en 45 ? Contraint-elle encore B-TO ?

## À regarder dans les tests

- **DE1** : le taux de chômage technique avec 14 lignes.
- **DE2** : l'indicateur CSR, s'il est affiché, avec 87 et 88 à 50 K€ et l'emballage recyclé sur B-TO.

## Pour la présentation

Baisser le stock de produits finis de 862 à 374 KU en an 1, c'est moins de matière et d'énergie dépensées pour des invendus. L'énergie des lignes coûte 1 € par unité produite [§6.1.1.1.1 p.57]. C'est un angle de présentation, pas une règle du jeu.

## Où sont les détails

- **La stratégie** : `BUSINESS_GAME_CLAUDE/STRATEGY/MIRAGE_STRATEGY_U33_T05.md` et le PDF, version 0.2. Nouvelle section 4.4, et mises à jour des sections 2, 4.1, 4.3, 5, 6, 7, 8, 9, 10 et 11.
- **Les calculs** : `BUSINESS_GAME_CLAUDE/STRATEGY/_build/model.py`, fonction `csr`.
- **La stratégie Codex** (`BUSINESS_GAME _CODEX/STRATEGY_REVIEW/`) n'a pas été modifiée.
