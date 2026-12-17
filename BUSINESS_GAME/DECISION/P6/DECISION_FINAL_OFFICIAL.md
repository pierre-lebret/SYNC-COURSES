# Decisions Firm 5 — P6 (vrai jeu, D6) — DÉCISION OFFICIELLE

- Univers 33, équipe 05, firme 5
- Tour : **D6, sixième vraie décision**, à déposer le vendredi 18/12/2026 à 9:00
- Préparé le 17/12/2026 à 23:55 et ajusté le 18/12 à 00:05, après lecture des résultats de la vraie P5 (`RESULTAT/P5/`) et des documents du trimestre 6 (`AI_CONTEXT/GAME_LOG/P6.md`) ; analyse préalable : `DECISION/P6/ANALYSE_DOCUMENTS_P6.md`
- **Exigences de l'équipe du 17/12 vers 23:00 [N39]** : produire plus et monter le stock de produits finis au coût le plus bas (conseil répété du professeur [A13]) ; investir dans des machines et dans la matière ; obtenir le label Mir'EcoCert ; RSE +5 à 10 % sur quatre notes ; R&D à 290 K€ ; rachat de 5 % de nos actions ; forte hausse du chiffre d'affaires et du résultat net ; trésorerie de fin entre 400 et 1 000 K€ ; pas d'étude H ; pas de délocalisation ; toutes les qualités à 35 au moins
- **Réponses de l'équipe aux quatre questions et plan approuvé [N40]** : 4 M1 commandées ; C à 55,00 € en TO avec remise MR à 12 % ; 095 = 3.00 et 101 = 0.50 ; publicité 500 + 500 et 45 vendeurs TO
- **Ajustement du 18/12 à 00:05 [N41]** : publicité ramenée de 500 + 500 à 440 + 440, pour gagner environ 120 K€ de résultat opérationnel ; les 45 vendeurs, le social et les budgets RSE sont gardés
- Saisi par :
- Date et heure de saisie :
- Vérifié à l'écran par (deuxième personne) :

**Les 82 lignes de l'export des décisions sont reprises une par une, dans l'ordre de l'export.** La colonne P5 est relue dans l'export `DECISION/P5/DECISION_P5_OFFICIAL.XLS`. Les lignes qui changent par rapport à P5 sont marquées ●.

Calculs : `STRATEGY_REVIEW/_build/mirage_model.py` (version du 17/12 à 23:46). Avec les ventes réelles, ce modèle retombe à 3, 9, 2, 31 et 5 K€ près sur le résultat opérationnel des vraies P1 à P5. **Les ventes de P6 sont des scénarios**, sans effet compté pour la publicité, les vendeurs, la remise de C-MR ni le label. Références : [U..] dans `AI_CONTEXT/GAME_LOG/RULE_UPDATES.md`, [N..] et [A..] dans `AI_CONTEXT/GAME_LOG/PROFESSOR_ADVICE.md`, [§..] dans le manuel.

## 0. Fiche de saisie : les valeurs à taper, dans l'ordre de l'écran

Une valeur par ligne de l'écran. ● = valeur différente de celle saisie en P5. Les raisons sont en section 2.

**PRODUCT A**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 011 | A TO Cat. Price (E/Unity) | **21.00** | 21.00 |
| 012 | Promotion  (E/Unity) | **0.30** | 0.30 |
| 013 | Production      (KU) | **615** ● | 770 |
| 014 | Produced Quality (%) | **100** | 100 |
| 015 | Recy. Packaging(Y/N) | **YES** | YES |
| 021 | A MR Cat. Price (E/Unity) | **21.00** | 21.00 |
| 022 | Rebate MR        (%) | **15.00** | 15.00 |
| 023 | Promotion  (E/Unity) | **0.50** | 0.50 |
| 024 | Production      (KU) | **215** ● | 195 |
| 025 | Produced Quality (%) | **35** ● | 30 |
| 026 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT B**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 031 | B TO Cat. Price (E/Unity) | **21.50** | 21.50 |
| 032 | Promotion  (E/UnitY) | **0.45** | 0.45 |
| 033 | Production      (KU) | **180** ● | 115 |
| 034 | Produced Quality (%) | **70** | 70 |
| 035 | Recy. Packaging(Y/N) | **YES** | YES |
| 041 | B MR Cat. Price (E/Unity) | **21.50** | 21.50 |
| 042 | Rebate MR        (%) | **7.30** | 7.30 |
| 043 | Promotion  (E/Unity) | **0.60** | 0.60 |
| 044 | Production      (KU) | **395** ● | 115 |
| 045 | Produced Quality (%) | **40** | 40 |
| 046 | Recy. Packaging(Y/N) | **YES** | YES |

**PRODUCT C**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 051 | C TO Cat. Price (E/Unity) | **55.00** | 55.00 |
| 052 | Promotion  (E/Unity) | **1.00** | 1.00 |
| 053 | Production      (KU) | **70** ● | 80 |
| 054 | Produced Quality (%) | **100** | 100 |
| 055 | Recy. Packaging(Y/N) | **YES** | YES |
| 061 | C MR Cat. Price (E/Unity) | **55.00** | 55.00 |
| 062 | Rebate MR        (%) | **12.00** ● | 9.00 |
| 063 | Promotion  (E/Unity) | **1.00** | 1.00 |
| 064 | Production      (KU) | **44** ● | 40 |
| 065 | Produced Quality (%) | **40** | 40 |
| 066 | Recy. Packaging(Y/N) | **YES** | YES |

**MARKETING**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 071 | Nb. of Salesmen T.O. | **45** ● | 40 |
| 072 | Commission (%   Sales) | **0.50** | 0.50 |
| 073 | Coded Studies (A..D) or N | **N** | N |
| 074 | Coded Studies (E..H) or N | **G** | G |
| 075 | Nb. of Salesmen M.R. | **12** | 12 |
| 076 | Quaterly bonus(E/Salesm.) | **600** | 600 |
| 078 | Advertising TO (K€) | **440** ● | 400 |
| 079 | Advertising MR (K€) | **440** ● | 400 |

**SUPPLY & MAINTENANCE**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 080 | Raw Mat. N order (KU/per) | **0** ● | 3100 |
| 081 | Contract Duration  1 to 4 | **0** ● | 4 |
| 082 | Raw Mat. S order (KU/per) | **600** ● | 2100 |
| 083 | Contract Duration  1 to 4 | **2** ● | 4 |
| 086 | Maintenance         (Y/N) | **YES** | YES |

**PRODUCTION**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 089 | Nb of active Mach. M1 (U) | **26** ● | 22 |
| 090 | Nb of active Mach. M2 (U) | **2** | 2 |
| 091 | Old Machines M1 sold  (U) | **0** | 0 |
| 092 | Machines M1 to buy    (U) | **4** | 4 |
| 093 | Machines M2 to buy    (U) | **0** ● | 1 |
| — | Recondition original M1 | **NO** | NO |
| 094 | Hiring/Dism. workers  (U) | **92** ● | 105 |
| 095 | Variat. Purch. Power  (%) | **3.00** ● | 2.00 |

**CSR**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 087 | Recycling Budget     (KE) | **400** ● | 350 |
| 088 | Adapted facilities   (KE) | **250** ● | 150 |
| 096 | Research and Develop.(KE) | **290** ● | 500 |
| — | Apply for EcoCert Label (Y/N) | **YES** ● | NO |

**FINANCES & STK MKT**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 097 | Long Term Loan       (KE) | **1500** ● | 4000 |
| 098 | Nb of quarters     2 to 8 | **8** | 8 |
| 101 | Social Effort         (%) | **0.50** ● | 0.00 |
| 102 | Short Term Loan      (KE) | **0** | 0 |
| 103 | Invoic.Fact.To BanK  (KE) | **3900** ● | 3000 |
| 104 | Commercial Discount   (%) | **0.00** | 0.00 |
| 105 | Dividends            (KE) | **200** | 200 |
| 106 | Early repay./LT Loan(Y/N) | **NO** | NO |
| 107 | Nb new shares issued (KU) | **0** | 0 |
| 108 | Offered Price N.S.    (E) | **0.00** | 0.00 |

**FORECASTS**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 121 | Sales Forecast (WT)  (KE) | **30320** ● | 30000 |
| 122 | Result Forecast      (KE) | **2500** ● | 3500 |
| 123 | Cash In Forecast     (KE) | **40780** ● | 32000 |
| 124 | Cash Out Forecast    (KE) | **40350** ● | 32000 |

**PURCHASE OR SALE OF STOCKS**

| N° | Libellé | À taper | P5 |
|---|---|---:|---:|
| 131 | Purch/Sale Shares F1 (Nb) | **0** | 0 |
| 132 | Purch/Sale Shares F2 (Nb) | **0** | 0 |
| 133 | Purch/Sale Shares F3 (Nb) | **0** | 0 |
| 134 | Purch/Sale Shares F4 (Nb) | **0** | 0 |
| 135 | Purch/Sale Shares F5 (Nb) | **37500** ● | 0 |

77 lignes : les 76 de l'écran de P5 et la ligne « Apply for EcoCert Label », ouverte par la notice du label. Les 5 autres lignes de l'export (109, 110, 136, 137, 138) ne sont pas à l'écran ; leurs valeurs (0) sont en section 2. **Si une ligne manque ou si une ligne inconnue apparaît, le signaler à l'animateur avant de valider.**

## 1. Le plan en une page

**L'idée du trimestre.** Faire tourner les 26 M1 au-dessus de la demande pour baisser le coût unitaire et constituer le stock de P7, demander le label, pousser la vente, racheter 5 % de nos actions, et financer le tout par l'escompte en gardant 400 à 1 000 K€ en caisse.

| Produit-canal | Stock de début | Production | Demande centrale (hypothèse) | Stock de fin central | Prix | Qualité |
|---|---:|---:|---:|---:|---|---:|
| A-TO | 52 KU | **615 KU** (770 en P5) | 600 KU | 67 KU | 21,00 € | 100 |
| A-MR | 0 | **215 KU** (195) | 205 KU | 10 KU | 17,43 € net | **35** |
| B-TO | 15 KU | **180 KU** (115) | 155 KU | 40 KU | 21,50 € | 70 |
| B-MR | 0 | **395 KU** (115) | 310 KU | 85 KU | 19,29 € net | 40 |
| C-TO | 40 KU | **70 KU** (80) | 58 KU | 52 KU | 55,00 € | 100 |
| C-MR | 14 KU | **44 KU** (40) | 34 KU | 24 KU | **48,4 € net** | 40 |

Production totale : **1519 KU** contre 1 315 en P5 (+15,5 %). Stock de produits finis en fin de P6 au central : **278 KU** contre 121 KU.

Comment chaque exigence est traduite :

| Exigence [N39] | Lignes | Ce que le calcul en dit |
|---|---|---|
| Produire plus, stock élevé au coût le plus bas | 013, 024, 033, 044, 053, 064, 089 = 26, 090 = 2, 094 = 92 | +15,5 % de production ; coût de production calculé de A-TO : 13,83 € (13,79 € en P5) |
| Nouvelles machines, plus de matière | 092 = 4, 082 = 600 sur 2 périodes | Les M1 arrivent en P7 ; la fibre N est déjà en excédent (3 049 KU en fin de P6) |
| Label Mir'EcoCert | Apply = YES, 025 = 35 | Les cinq conditions sont remplies en fin de P5 |
| RSE +5 à 10 % | 095 = 3.00, 101 = 0.50, 087 = 400, 088 = 250, aucun saisonnier | Recyclage environ +8 % ; RH +4,5 à +6 % ; adaptations −2 à +6 % ; éthique financière +0,8 % au plus (section 5) |
| R&D à 290 K€ | 096 = 290 | Indice estimé 55,29 |
| Rachat de 5 % de nos actions | 135 = 37500 | Environ 1 875 K€ à 50,0 € |
| Forte hausse du chiffre d'affaires et du résultat net | 071, 078, 079, 062 | Central : +14,5 % et +7,8 % sur P5 |
| Trésorerie entre 400 et 1 000 K€ | 103 = 3900 | 915 K€ au central, 493 au haut, 1 541 au bas |
| Pas d'étude H, pas de délocalisation | 074 = G ; aucun contrat avec la firme 0 | — |

## 2. Les 82 lignes

### PRODUCT A (11 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 011 | A TO Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Inchangé. En P5 : F4 à 19,70 (1 087 KU), F1 à 20,80, nous à 21,00, F2 et F3 à 21,60, imports à 18,13 [screen Competition, P5]. 718 KU vendus sans rupture |
| 012 | Promotion  (E/Unity) | oui | 0.30 | **0.30** | Inchangée |
| 013 | Production      (KU) | oui | 770 | **615** ● | Demande centrale 600 KU : 718 KU vendus en P5 × 0,86 de saison (marchés réels de P1 et P2 [Study G(2)]), moins 5 % pour le retour des imports [Telex P6, TX62]. Stock de début : 52 KU. 615 KU laissent environ 67 KU pour P7. Marge sur marché la plus haute de A et B : 5,09 € [screen Profit/Product, P5] |
| 014 | Produced Quality (%) | oui | 100 | **100** | 100 % de fibre N, haut de gamme |
| 015 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 021 | A MR Cat. Price (E/Unity) | oui | 21.00 | **21.00** | Égal au prix catalogue de A-TO [§2.2.1 p.20] |
| 022 | Rebate MR        (%) | oui | 15.00 | **15.00** | Inchangée. Net 17,43 € au-delà de 200 KU vendus (un point de remise automatique par 100 KU [U36]) ; 17,64 € en P5. En P5 : imports 16,53, F4 17,04, F3 17,89, F1 18,25 |
| 023 | Promotion  (E/Unity) | oui | 0.50 | **0.50** | Inchangée |
| 024 | Production      (KU) | oui | 195 | **215** ● | 195 KU vendus en P5 avec 2,25 % de rupture ; marché A-MR × 1,05 au deuxième trimestre : 205 KU. 215 KU laissent 10 KU pour P7 |
| 025 | Produced Quality (%) | oui | 30 | **35** ● | **30 → 35, exigence de l'équipe [N39]** : la première condition du label (« a minimum quality of 30% ») est tenue avec une marge. 5 points d'écart, stock nul : pas de solde [§3.2.2.2 p.27-28]. 1,75 unité de N et 3,25 de S par produit |
| 026 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT B (11 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 031 | B TO Cat. Price (E/Unity) | oui | 21.50 | **21.50** | Inchangé. En P5 : imports 20,18, F4 20,70, F1 21,40, nous 21,50, F2 21,90, F3 23,00 |
| 032 | Promotion  (E/UnitY) | oui | 0.45 | **0.45** | Inchangée |
| 033 | Production      (KU) | oui | 115 | **180** ● | 100 KU vendus en P5 ; marché B-TO × 1,61 au deuxième trimestre (marchés réels de P1 et P2) : 155 KU. Stock de début : 15 KU. 180 KU laissent environ 40 KU pour le pic de P7 |
| 034 | Produced Quality (%) | oui | 70 | **70** | Inchangée : 70, saisie par l'équipe en P5 [N37]. 4,9 unités de N et 2,1 de S par produit |
| 035 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |
| 041 | B MR Cat. Price (E/Unity) | oui | 21.50 | **21.50** | Égal à 031 : un seul prix catalogue par produit [§2.2.1 p.20] |
| 042 | Rebate MR        (%) | oui | 7.30 | **7.30** | Inchangée. Net 19,29 € au-delà de 300 KU vendus (un point de remise automatique par 100 KU [U36]) ; 19,72 € en P5 |
| 043 | Promotion  (E/Unity) | oui | 0.60 | **0.60** | Inchangée |
| 044 | Production      (KU) | oui | 115 | **395** ● | 115 KU vendus en P5 avec 43,14 % de rupture, soit 165 KU de demande ; marché B-MR × 1,94 au deuxième trimestre : 310 KU retenus. 395 KU laissent environ 85 KU pour le pic de P7 (marché × 1,40). En rupture depuis trois trimestres |
| 045 | Produced Quality (%) | oui | 40 | **40** | Inchangée : 40 [N29]. 2,8 unités de N et 4,2 de S par produit |
| 046 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### PRODUCT C (11 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 051 | C TO Cat. Price (E/Unity) | oui | 55.00 | **55.00** | **Choix de l'équipe [N40] : 55,00 € maintenu en TO.** En P5 : F4 et F2 à 52,00 €, imports à 56,43 € [screen Competition, P5] |
| 052 | Promotion  (E/Unity) | oui | 1.00 | **1.00** | Inchangée ; F4 et F2 sont à 1,00 € |
| 053 | Production      (KU) | oui | 80 | **70** ● | 40 KU vendus en P5 (trimestre de lancement), 40 KU en stock. Demande centrale 58 KU (hypothèse : 20 à 25 % du marché après le lancement). 70 KU laissent environ 52 KU |
| 054 | Produced Quality (%) | oui | 100 | **100** | Inchangée : 100 % de fibre N, 10 unités par produit |
| 055 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] : 1,10 € par unité vendue |
| 061 | C MR Cat. Price (E/Unity) | oui | 55.00 | **55.00** | Égal à 051 [§2.2.1 p.20] |
| 062 | Rebate MR        (%) | oui | 9.00 | **12.00** ● | **9 % → 12,0 %, choix de l'équipe [N40].** Net 48,4 €, entre F4 (46,80 €) et F2 (49,40 €) ; imports 49,59 €. Nous étions les plus chers. Coût à ventes égales : environ 55 K€ |
| 063 | Promotion  (E/Unity) | oui | 1.00 | **1.00** | Inchangée |
| 064 | Production      (KU) | oui | 40 | **44** ● | 26 KU vendus en P5, 14 KU en stock ; demande centrale 34 KU. 44 KU laissent environ 24 KU |
| 065 | Produced Quality (%) | oui | 40 | **40** | Inchangée : 40, saisie par l'équipe en P5 [N37] ; égale à celle du stock. Au-dessus des 35 demandés |
| 066 | Recy. Packaging(Y/N) | oui | YES | **YES** | RSE [U03] |

### MARKETING (8 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 071 | Nb. of Salesmen T.O. | oui | 40 | **45** ● | **40 → 45, choix de l'équipe [N40].** Embauche libre, 1 000 € × indice par vendeur [§2.1.3.1 p.19] |
| 072 | Commission (%   Sales) | oui | 0.50 | **0.50** | Inchangée |
| 073 | Coded Studies (A..D) or N | oui | N | **N** | Aucune étude A à D. Saisir N, ne pas laisser vide |
| 074 | Coded Studies (E..H) or N | oui | G | **G** | Étude de marché à chaque période [N4]. **Pas d'étude H : exigence de l'équipe [N39].** Ne jamais ressaisir F |
| 075 | Nb. of Salesmen M.R. | oui | 12 | **12** | Inchangé |
| 076 | Quaterly bonus(E/Salesm.) | oui | 600 | **600** | Inchangée |
| 078 | Advertising TO (K€) | oui | 400 | **440** ● | **400 → 440.** Choix de l'équipe : 500 [N40], ramené à 440 le 18/12 pour limiter à environ 400 K€ le coût des choix sociaux et commerciaux [N41]. Une unité vendue en plus rapporte 9 à 11 € avant main-d'œuvre |
| 079 | Advertising MR (K€) | oui | 400 | **440** ● | **400 → 440** : même ajustement que 078 [N40, N41] |

### SUPPLY & MAINTENANCE (5 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 080 | Raw Mat. N order (KU/per) | oui | 3100 | **0** ● | **Saisir 0 : toute valeur ajouterait un troisième contrat** [§3.2.3.2 p.28]. Disponible en P6 : 3 098 KU en stock + 6 200 KU livrés par les deux contrats (1,482 € et 1,334 €) = 9 298 KU, pour 6 248 KU de besoin. Au tarif de P6, la fibre N coûte 1,668 à 2,085 € [screen Raw Materials, P5] |
| 081 | Contract Duration  1 to 4 | oui | 4 | **0** ● | Aucun nouveau contrat de N |
| 082 | Raw Mat. S order (KU/per) | oui | 2100 | **600** ● | **Commande de fibre S, exigence « plus de matière » [N39].** Besoin de P6 : 2 968 KU pour 1 193 KU en stock et 2 100 KU livrés par le contrat de P5. 600 KU par période sur deux périodes à 1,170 € (moins de 1 000 KU, deux périodes) [screen Raw Materials, P5]. Couvre le pic de B en P7 |
| 083 | Contract Duration  1 to 4 | oui | 4 | **2** ● | Deux périodes : P6 et P7 |
| 086 | Maintenance         (Y/N) | oui | YES | **YES** | Sans entretien, 5 % de capacité perdus par trimestre [§3.4.3.2 p.34] |

### PRODUCTION (8 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 089 | Nb of active Mach. M1 (U) | oui | 22 | **26** ● | **Les 26 M1** : 1 407 KU théoriques [export P5], 1340 KU à 95,2 % de présence, pour 1405 KU demandés, soit 4,9 % d'heures supplémentaires. Pas plus : des grèves sont annoncées [MirageNews P6 p.1] et au-delà de 10 % l'heure coûte trois fois [U79 à U86] |
| 090 | Nb of active Mach. M2 (U) | oui | 2 | **2** | 2 des 3 M2 : 114 KU en heures normales pour 114 KU de C. La troisième reste à l'arrêt : la demande de C est d'environ 90 KU par trimestre |
| 091 | Old Machines M1 sold  (U) | oui | 0 | **0** | Aucune vente : 26 K€ pièce [MirageNews P6 p.1] |
| 092 | Machines M1 to buy    (U) | oui | 4 | **4** | **4 M1, choix de l'équipe [N40], exigence « investir dans de nouvelles machines » [N39].** 350 K€ pièce pour une commande de P6 [U69], soit 1 400 K€ hors taxe, livrées et payées en P7. Capacité M1 de P7 : 1 667 KU théoriques |
| 093 | Machines M2 to buy    (U) | oui | 1 | **0** ● | Aucune M2 : une ligne M2 est déjà à l'arrêt |
| — | Recondition original M1 | oui | NO | **NO** | Fait en P2, une seule fois [U15] |
| 094 | Hiring/Dism. workers  (U) | oui | 105 | **92** ● | **92 embauches.** 705 ouvriers + 92 = 797 ; aucun départ en retraite au trimestre pair. Postes : 200 en atelier M + 28 lignes × 20 = 760 [§3.3.1 p.29]. À 4 % de congés (taux de P2), 765,1 présents : 5 de marge pour ne pas avoir de saisonniers, qui feraient chuter la note RH |
| 095 | Variat. Purch. Power  (%) | oui | 2.00 | **3.00** ● | **3,0 %, choix de l'équipe [N40]**, pour la note RH (objectif +5 à 10 % [N39]) et face aux grèves annoncées. Salaire moyen de P5 : 1 262 € chez nous et chez F1 à F3, 1 324 € chez F4 [Studies, P5]. Environ 65 K€ par point et par trimestre, acquis |

### CSR (4 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 087 | Recycling Budget     (KE) | oui | 350 | **400** ● | **350 → 400 [N39].** « Waste management and recycling » : 76,24 en P5 (+19,8 % avec 350 K€). L'effectif passe de 705 à 797 : 400 K€ gardent le budget par salarié. Attendu : environ 82,5, soit +8 % (calcul) |
| 088 | Adapted facilities   (KE) | oui | 150 | **250** ● | **150 → 250 [N39].** « Facilities and accessibility » a baissé de 90,79 à 87,26 à budget inchangé pendant que l'effectif montait. Attendu : entre −2 % (cible inchangée) et +6 % (cible de P4 retrouvée) ; relation non documentée |
| 096 | Research and Develop.(KE) | oui | 500 | **290** ● | **290, exigence de l'équipe [N39].** L'indice suit l'actif net [U109] : estimé à 55,29 (55,26 en P5 ; seuil du label : 50). Fibre consommée : −1,057 % sur tous les produits [U110] |
| — | Apply for EcoCert Label (Y/N) | attendu à l'écran | NO | **YES** ● | **YES, exigence de l'équipe [N39].** Conditions [Label notice P6 ; U127] et nos valeurs de fin de P5 : qualité d'au moins 30 partout (35 au moins avec 025) ; RH 74,33 > 70 ; recyclage 76,24 > 60 ; adaptations 87,26 > 70 ; R&D 55,26 > 50. Effet à P+1 ; **à redemander à chaque période**. Si la ligne n'est pas à l'écran, le demander à l'animateur |

### FINANCES & STK MKT (12 lignes, dont 2 absentes de l'écran)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 097 | Long Term Loan       (KE) | oui | 4000 | **1500** ● | **1 500 K€, proposition de l'IA approuvée avec le plan [N40]** : finance les 4 M1 payées en P7 (1 680 K€ taxes comprises) [A9]. Reçu en P7 [§5.2.2.1.1 p.48]. Taux : 10 % × 0,75 = 7,5 % l'an. Plafond : 12 400 K€ à l'écran [screen Messages, P5], environ 9 380 K€ avec le ratio de 60 % de la newsletter. Repli : 0 |
| 098 | Nb of quarters     2 to 8 | oui | 8 | **8** | 8 trimestres. Repli : 0 si 097 = 0 |
| 101 | Social Effort         (%) | oui | 0.00 | **0.50** ● | **0,5, choix de l'équipe [N40].** S'ajoute au 0,50 saisi en P1 : 1,0 % de la masse salariale au total. **Acquis : ne se retire pas** [§4.3.2 p.41]. Environ 26 K€ par trimestre. Effet sur la note RH jamais testé. **En P7, ressaisir 0.00 : les décisions s'additionnent** |
| 102 | Short Term Loan      (KE) | oui | 0 | **0** | Aucun crédit court terme |
| 103 | Invoic.Fact.To BanK  (KE) | oui | 3000 | **3900** ● | **Escompte de 3 900 K€**, pour finir entre 400 et 1 000 K€ [N39]. Sans lui : −2 930 K€ au central. P6 paie 13 074 K€ de fibre, 5 294 K€ de TVA, 1 980 K€ de machines et environ 1 875 K€ d'actions. Coût : 0,9 × 9,5 % / 4 = 2,14 %, soit 83 K€. Plafond : 40 % des créances clients [MirageNews P5 p.1] |
| 104 | Commercial Discount   (%) | oui | 0.00 | **0.00** | Pas d'escompte accordé aux clients |
| 105 | Dividends            (KE) | oui | 200 | **200** | Inchangé à 200 K€ (0,27 € par action). Le rachat d'actions prend déjà environ 1 875 K€ |
| 106 | Early repay./LT Loan(Y/N) | oui | NO | **NO** | Aucun remboursement anticipé |
| 107 | Nb new shares issued (KU) | oui | 0 | **0** | Aucune augmentation de capital |
| 108 | Offered Price N.S.    (E) | oui | 0.00 | **0.00** | Aucune augmentation de capital |
| 109 | No Firm  to buy | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P5. Ligne de l'offre publique d'achat [U124]. **Aucune offre : interdites avant P7** [Telex P6, TX61] |
| 110 | Offered Price         (E) | hors écran | 0.00 | **0.00** | Ligne de l'export, absente de l'écran de saisie jusqu'en P5. Prix offert dans une offre publique d'achat. Aucune offre |

### FORECASTS (4 lignes)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 121 | Sales Forecast (WT)  (KE) | oui | 30000 | **30320** ● | Chiffre d'affaires du scénario central (30 320 K€) |
| 122 | Result Forecast      (KE) | oui | 3500 | **2500** ● | Résultat net du scénario central (2 497 K€) |
| 123 | Cash In Forecast     (KE) | oui | 32000 | **40780** ● | Encaissements : 28 765 − 318 + 2 568 de TVA + 64 + 1 800 de bons de caisse + 4 000 d'emprunt long + 3 900 d'escompte = 40 780 [screen Detail of Balance Sheet, Messages, P5] |
| 124 | Cash Out Forecast    (KE) | oui | 32000 | **40350** ● | Décaissements du scénario central, rachat d'actions compris à 50,0 € : 40 353 |

### PURCHASE OR SALE OF STOCKS (8 lignes, dont 3 absentes de l'écran)

| N° | Libellé de l'export | Écran P6 | P5 saisi | **P6 à saisir** | Raison |
|---|---|---|---:|---:|---|
| 131 | Purch/Sale Shares F1 (Nb) | oui | 0 | **0** | Aucun achat d'actions d'un concurrent : aucun effet sur le résultat opérationnel ni sur la RSE, et F1, F2, F3 sont sous le nominal (section 6) |
| 132 | Purch/Sale Shares F2 (Nb) | oui | 0 | **0** | Aucun achat d'actions d'un concurrent : aucun effet sur le résultat opérationnel ni sur la RSE, et F1, F2, F3 sont sous le nominal (section 6) |
| 133 | Purch/Sale Shares F3 (Nb) | oui | 0 | **0** | Aucun achat d'actions d'un concurrent : aucun effet sur le résultat opérationnel ni sur la RSE, et F1, F2, F3 sont sous le nominal (section 6) |
| 134 | Purch/Sale Shares F4 (Nb) | oui | 0 | **0** | Aucun achat d'actions d'un concurrent : aucun effet sur le résultat opérationnel ni sur la RSE, et F1, F2, F3 sont sous le nominal (section 6) |
| 135 | Purch/Sale Shares F5 (Nb) | oui | 0 | **37500** ● | **37500 : rachat de 5 % de nos actions, exigence de l'équipe [N39].** 5 % de 750 000 actions [§5.1.1.1.1 p.46]. Autorisé jusqu'à 10 % depuis P5 [Telex P5, TX56]. Unité : nombre d'actions (libellé « (Nb) » ; `01_DECISIONS.md` §8). Exécuté au cours de fin de P6, inconnu : 1 623 K€ à 43,27 €, 1 875 K€ à 50,0 € (retenu ici), 2 250 K€ à 60 €. **Vérifier l'unité à l'écran avant de valider** |
| 136 | Purch/Sale Shares F6 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P5. L'univers compte 5 firmes |
| 137 | Purch/Sale Shares F7 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P5. L'univers compte 5 firmes |
| 138 | Purch/Sale Shares F8 (Nb) | hors écran | 0 | **0** | Ligne de l'export, absente de l'écran de saisie jusqu'en P5. L'univers compte 5 firmes |

Contrôle du nombre de lignes : 11 + 11 + 11 + 8 + 5 + 8 + 4 + 12 + 4 + 8 = **82**, dont 77 attendues à l'écran et 5 hors écran. 31 lignes changent par rapport à P5.

## 3. Contrôles avant de valider

1. **Production** : 013 = 615, 024 = 215, 033 = 180, 044 = 395 (total 1405) ; 053 = 70, 064 = 44 (total 114).
2. **021 = 011 = 21.00, 041 = 031 = 21.50, 061 = 051 = 55.00.**
3. **Qualités : 014 = 100, 025 = 35, 034 = 70, 045 = 40, 054 = 100, 065 = 40.** Seule 025 change.
4. **062 = 12.00** (remise de C-MR). 022 = 15.00 et 042 = 7.30 inchangées.
5. **Apply for EcoCert Label = YES.**
6. **089 = 26 et 090 = 2.** 092 = 4, 093 = 0, 091 = 0. Recondition = NO.
7. **094 = 92. 095 = 3.00. 101 = 0.50.**
8. **080 = 0 et 081 = 0** (ne pas laisser 3100 et 4). **082 = 600 et 083 = 2** (ne pas laisser 2100 et 4).
9. **071 = 45, 075 = 12, 078 = 440, 079 = 440.**
10. **087 = 400, 088 = 250, 096 = 290.**
11. **073 = N, 074 = G** : ni H, ni F.
12. **103 = 3900. 097 = 1500, 098 = 8. 102 = 0.**
13. **105 = 200.**
14. **135 = 37500** : vérifier que l'écran attend un nombre d'actions. 131 à 134 = 0.
15. **121 à 124** : 30320, 2500, 40780, 40350.
16. Une deuxième personne relit à l'écran. Après le dépôt, exporter les décisions dans `DECISION/P6/DECISION_P6_OFFICIAL.XLS`.

**Piège de ce tour : les lignes 080 à 083.** L'écran peut reprendre les valeurs de P5 (3100, 4, 2100, 4). Les laisser signerait deux contrats de plus.

## 4. Ce que ces décisions devraient donner

| | Bas (−15 %) | Central | Haut (+10 %) | P5 réalisé |
|---|---:|---:|---:|---:|
| Ventes A-TO, KU | 510 | 600 | 660 | 718 |
| Ventes A-MR, KU | 174 | 205 | 215 | 195 |
| Ventes B-TO, KU | 132 | 155 | 170 | 100 |
| Ventes B-MR, KU | 264 | 310 | 341 | 115 |
| Ventes C-TO, KU | 49 | 58 | 64 | 40 |
| Ventes C-MR, KU | 29 | 34 | 37 | 26 |
| **Chiffre d'affaires, K€** | 25 865 | **30 320** | 33 169 | 26 471 |
| **Résultat opérationnel, K€** | 2 977 | **4 268** | 5 141 | 3 832 |
| **Résultat net, K€** | 1 645 | **2 497** | 3 073 | 2 316 |
| **Trésorerie de fin, K€** | 1 541 | **915** | 493 | 2 288 |
| Stock de produits finis, KU | 483 | **278** | 152 | 121 |
| Stock fin A-TO / A-MR / B-TO / B-MR / C-TO / C-MR, KU | 157 / 41 / 64 / 132 / 60 / 29 | 67 / 10 / 40 / 85 / 52 / 24 | 7 / 0 / 25 / 54 / 46 / 20 | 52 / 0 / 15 / 0 / 40 / 14 |
| Stock de produits finis, K€ | 7 449 | 4 473 | 2 622 | 2 015 |
| Fibre N / fibre S en fin de période, KU | 3 049 / 925 | 3 049 / 925 | 3 049 / 925 | 3 098 / 1 193 |
| Indice R&D estimé | 55,29 | 55,29 | 55,29 | 55,26 |

**Hypothèses de ventes.** Notre part de la demande de P5 appliquée au marché de P5 [Study G(2), P5], multiplié par la saison observée l'an dernier entre les mêmes trimestres (A-TO 0,86 ; A-MR 1,05 ; B-TO 1,61 ; B-MR 1,94 ; C-TO 0,89 ; C-MR 0,81), moins 5 % pour le retour des imports [Telex P6, TX62] et la campagne GreenWarriors [MirageNews P6 p.1]. C : 20 à 25 % du marché après le trimestre de lancement. **Aucun gain de ventes n'est compté** pour la publicité, les 5 vendeurs, la remise de C-MR et le label (effet à P+1) : s'ils portent, le résultat est au-dessus du central. En P5, le scénario central s'était trompé de 53 KU sur le produit C.

- Présence 95,2 % et congés payés 4 % (taux de P2). Heures supplémentaires : 4,9 %. Saisonniers : 0,0. Ouvriers sans poste : 5,1.
- Coût de production calculé : A-TO 13,83 €, A-MR 12,66 €, B-TO 15,83 €, B-MR 15,07 €, C-TO 20,71 €, C-MR 18,55 € (13,79 / 12,38 / 15,62 / 14,78 / 20,48 / 18,07 € en P5).
- Impôt 34 %. Rachat d'actions compté à 50,0 € : il ne touche que la trésorerie.
- Une grève de 5 % en P6 porterait les heures supplémentaires à 10,4 % et le résultat opérationnel central à 3 999 K€.

## 5. Alertes

- **« Financial ethics » ne peut pas gagner 5 %.** Elle est à 98,44 sur 100 et a toujours gagné la moitié de l'écart restant : environ 99,2 en P6, soit +0,8 %.
- **RSE attendue** (calcul sur les cinq périodes ; le jeu ne donne aucune formule) : « Waste management and recycling » environ 82,5 (+8 %) ; « Ethical human resources management » 77,5 à 78,8 (+4,5 à +6 %), sous réserve qu'il n'y ait aucun saisonnier ; « Facilities and accessibility » entre 85,5 (−2 %) et 93 (+6 %) ; « Ecological impact (machines) » environ 61,5 (+3 %). L'objectif de +5 à 10 % est probable pour le recyclage, possible pour la RH, incertain pour les adaptations.
- **Label** : demandé sur les valeurs ci-dessus. La note RH doit rester au-dessus de 70 : pas de saisonniers, en P6 comme en P7. Le label se redemande à chaque période.
- **Rachat d'actions** : le prix d'exécution est le cours de fin de P6, inconnu. Chaque euro de cours en plus coûte 37,5 K€ de trésorerie ; à 60 €, la trésorerie centrale serait de 540 K€. Il est financé par l'escompte (environ 40 K€ de frais). Aucun document ne dit son effet sur le cours ni sur la note « Financial ethics » ; le telex parle d'une mesure « the object of sometimes harsh criticism » [Telex P5, TX56].
- **Les 4 M1 commandées ne tourneront pas en P7.** Avec 777 ouvriers et 21 % de congés payés, 20,7 lignes seulement seront servies, pour 26 M1 et 3 M2 déjà en place. Elles serviront en P8, avec environ 85 embauches.
- **Coût des choix sociaux et commerciaux de P6** : avec la politique de P5 (publicité 400 + 400, 40 vendeurs, +2 %, pas d'effort social, budgets 350 et 150, remise C-MR 9 %), le résultat opérationnel central serait de 4 667 K€ au lieu de 4 268, soit 399 K€ d'écart. Il faut environ 40 KU vendus en plus pour le couvrir.
- **Stock de produits finis** : 4 473 K€ au central, 7 449 K€ au bas. Le ratio FIN007 « Circulation of Finished Goods Stock » serait de 10,7 % au central et 18,3 % au bas ; au-dessus de 10 %, la note perd un cran et le coefficient sur les taux de nos prochains emprunts monte [§5.2.2.3 p.50-51]. L'escompte n'est pas concerné.
- **Fibre N** : 3 049 KU en stock fin P6 et 6 200 KU livrés en P7. Aucune commande à passer avant P8.
- **P7** : pic de B et 21 % de congés. Même avec 278 KU de stock, il faudra embaucher ou accepter des saisonniers ; à décider en D7 avec les ventes de P6.
- **Grèves annoncées** [MirageNews P6 p.1] : aucun taux n'est donné. La production est réglée à 4,9 % d'heures supplémentaires pour garder de la marge sous 10 %.
- **Écarts de qualité entre canaux** : 65 points pour A, 30 pour B, 60 pour C. Le manuel en autorise 10 [§3.2.2.2 p.27-28] ; le logiciel l'accepte [U113]. Choix de l'équipe [N14, N29, N37].
- **Sous-traitance** : aucun contrat de vente ou d'achat de produits finis n'est compté en P6. Un contrat se signe par écrit entre les deux firmes et se remet au professeur [Telex P6, TX60B].

## 6. Offres publiques d'achat : lecture du manuel et opportunités

Source : `BLACKBOARD_CONTENT/P6 EN - Man_OPA.pdf`, copié dans `AI_CONTEXT/GAME_LOG/P6.md` section 2.3 ; règles U123 et U124.

| Règle | Ce qu'elle dit | Conséquence |
|---|---|---|
| Date | Offres autorisées « from period 7 onwards » [Telex P6, TX61] | **Rien à saisir en D6** (109 = 0, 110 = 0.00) |
| Calendrier | Décision en T, offre publique pendant T+1, résultat avec les résultats de T+1 [§12 p.11] | Une offre décidée en D7 aboutit avec les résultats de P8 |
| Majorité | La moitié des actions plus une, par un seul actionnaire ; 30 % au plus par achats en bourse [ch.1 p.10] | Il faut une offre pour contrôler une firme |
| Prix | L'offre échoue si le cours de la cible dépasse le prix offert ; elle est irrévocable et sans limite de quantité [§12 p.11] | Un cours élevé protège ; une offre trop généreuse peut coûter très cher |
| Autorisation | Capacité de financement d'au moins 55 % de la valeur boursière de la cible [§133 p.12] | Voir le tableau ci-dessous |
| Frais | 6 % de la moitié du capital nominal de la cible, en services administratifs, même en cas d'échec [§151 p.13] | 450 K€ sur le résultat opérationnel pour une cible au capital de 15 000 K€ |
| Après | Comptes séparés, aucun transfert de capitaux sauf dividendes ; la firme contrôlée ne décide rien sans l'accord de l'actionnaire [§22 p.16] | Aucun gain d'exploitation pour l'initiateur d'ici P8 |

| | Cours P5 | Valeur boursière, K€ | 55 % à financer, K€ | Moitié des actions au cours de P5, K€ |
|---|---:|---:|---:|---:|
| F1 | 14,79 | 11 093 | 6 101 | 5 546 |
| F2 | 14,09 | 10 568 | 5 812 | 5 284 |
| F3 | 17,80 | 13 350 | 7 343 | 6 675 |
| F4 (900 000 actions) | 68,15 | 61 335 | 33 734 | 30 668 |
| **Nous** | 43,27 | 32 453 | 17 849 | 16 226 |

- **Lancer une offre (en D7) : non conseillé.** F1, F2 ou F3 sont à notre portée, mais le calcul ne montre aucun gain avant la fin du jeu, pour 450 K€ de résultat opérationnel en moins et 5 à 7 M€ d'actions de firmes que les banques disent « condemned » [MirageNews P6 p.1].
- **Acheter des actions de concurrents en P6** (lignes 131 à 134, 15 % par période) : possible, sans effet sur le résultat opérationnel ni sur la RSE. Sans intérêt.
- **Être la cible** : seule F4 a la taille. Chaque euro de cours renchérit une offre sur nous de 375 K€. Le rachat de 5 % retire 37 500 actions du marché ; le manuel ne dit pas si elles comptent dans la majorité. Si une offre réussissait, notre cours de P8 prendrait le prix de l'offre [§12 p.11].
- **À demander à la conférence de vendredi 9:00** : une offre décidée en P7 compte-t-elle dans la note, pour l'initiateur et pour la cible ?

## 7. Contre les conseils du professeur

| Conseil | Ce que fait D6 |
|---|---|
| A13 : produire plus, le marché peut absorber plus | Suivi : 1519 KU produits (+15,5 %), stock porté à environ 278 KU |
| A1, A6 : plus bas coût, coûts fixes répartis | Suivi : 28 lignes en service ; coût de A-TO calculé à 13,83 € |
| A2 : coût de revient | Suivi : coûts par produit de P5 lus et recalculés |
| A3 : fonds de roulement | Le stock monte (9 660 K€ de stocks en fin de P6) : choix de l'équipe |
| A4, A10 : nouvelles machines | Suivi : 4 M1 commandées |
| A5 : cohérence, deux canaux | Suivi : six couples sur les deux canaux, prix catalogue inchangés |
| A7 : contrats d'avance, études utiles | Contrat de fibre S. Étude H non prise : choix de l'équipe |
| A8 : masse salariale | Elle monte : 92 embauches, +3,0 %, effort social |
| A9 : le cash ; long terme pour l'investissement | Suivi : escompte pour le besoin de P6, emprunt long de 1 500 K€ pour les machines |
| A11 : priorité à C-TO | Suivi : prix TO maintenu, 70 KU produits |
| A12 : l'indice R&D se déprécie | Suivi : 290 K€ pour tenir l'indice |
| A0 : RSE | Suivi : budgets relevés, salaires, label demandé, aucun licenciement |
| N6 : pas de tour sacrifié | Respecté |

## 8. Engagements pris par ces décisions

- 4 machines M1 : 1 400 K€ hors taxe à payer en P7 ; elles ne se revendent pas [§3.4.4 p.34].
- Contrat de fibre S : 600 KU en P6 et en P7 à 1,170 €.
- 92 ouvriers et 5 vendeurs embauchés ; +3,0 % de pouvoir d'achat et 0,5 point d'effort social, acquis.
- Emprunt long de 1 500 K€ reçu en P7, remboursé sur 8 trimestres.
- 37500 actions rachetées, portées en immobilisations financières.
- Label : à redemander en D7 et en D8.

## 9. Ce qui est prévu pour D7

- Lire les ventes de P6, les ruptures, les notes RSE, le label et le taux de grève.
- **Effectifs de P7** : 20 départs en retraite, 21 % de congés ; embauches ou saisonniers.
- 089 et 090 selon les lignes servies ; les 4 M1 neuves attendent P8.
- **Ressaisir 0 en 080 à 083 et 0.00 en 101** ; « Apply for EcoCert Label » = YES.
- Fibre S du pic de B ; aucune fibre N avant P8.
- OPA : lignes 109 et 110 ouvertes ; suivre la conférence de 9:00.
