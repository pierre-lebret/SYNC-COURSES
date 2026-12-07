# PYTHON_FINAL : cours 8012 "Turn Data into Insights & Predictive Models" (EDHEC, S. Feghali)

## Contenu du dossier

- `COURSE/` : slides PDF des chapitres 0 à 5, notebooks d'exercices dans `COURSE/EXERCICE/`, données dans `COURSE/EXERCICE/CSV/`, révisions dans `COURSE/REVIEW-TRAINING/`, messages de la prof dans `COURSE/PROFESSOR_MESSAGES/`.
- `PYTHON_DOSSIER/Final_Project_26.pdf` : énoncé du projet de groupe (dataset Bank Marketing, 6 tasks, 100 points).
- `PYTHON_MIDTERME/30_November/` : premier rendu, Tasks 1 et 2 (rendu et vérifié par Pierre, ne pas modifier).
- `PYTHON_MIDTERME/10_Decembre/` : rendu final du 10 décembre 2026.

## Règles de travail pour le projet de groupe

1. **Code du cours uniquement.** Tout code écrit dans un notebook du projet doit exister dans un notebook de `COURSE/EXERCICE/` ou sur une slide de `COURSE/`. Ne rien inventer. Avant d'écrire, lire le cours.
2. **Quand le cours montre deux méthodes pour la même chose, demander à Pierre laquelle utiliser.** Ne pas choisir seul.
3. **Même forme que le notebook Tasks 1 et 2** : titre de task en `###`, sous-sections en `#### 3.1 ...`, mentions "(bonus)" pour ce qui dépasse l'énoncé, une ligne de commentaire en tête des cellules de code, interprétations en puces `- variable: ...`, paragraphe "Marketing reading:", conclusion en puces `- Idée = ...`. Anglais simple, "we".
4. **En-tête** : Group 9 (Gianni BOU ANICH--TAIEB, Pierre LEBRET, Lucas RYCKEBOER, Shana TAIB, Zachary VAN MONTAGU), Professor: S. Feghali, Ph.D.

## Ce que le cours ne contient pas (vérifié le 7 décembre 2026)

Recherche faite dans les 16 notebooks, le texte de tous les PDF et les captures d'écran de code des slides :

- aucun code qui transforme une colonne texte en nombres : pas de `pd.get_dummies`, `map`, `replace` sur une colonne, `astype`, `LabelEncoder` ;
- pas de `r2_score` sur les slides (seulement en commentaire dans les notebooks), pas de `mean_squared_error`, `accuracy_score`, `precision_score`, `recall_score`, `f1_score` ;
- pas de `scipy.stats.f_oneway`, pas de `statsmodels` pour la régression (`ols` sert seulement à l'ANOVA) ;
- pas de `stratify`, `max_iter`, `class_weight` ; `StandardScaler` seulement avec la PCA ;
- `pd.crosstab` toujours sans `margins` ni `normalize`.

## Décisions de Pierre pour le rendu final (7 décembre 2026)

| # | Sujet | Décision |
|---|---|---|
| 1 | Périmètre | Notebook + présentation PowerPoint de 7 slides + zip |
| 2 | Notebook | Un seul notebook fusionné Tasks 1 à 6 |
| 3 | Noms | `GROUP_9_Final_Project.ipynb` et `GROUP_9_Final_Project.zip` dans `PYTHON_MIDTERME/10_Decembre/` |
| 4 | Tasks 1 et 2 | Copie exacte, mot pour mot. Seuls changements : ligne de titre de l'en-tête et cellule `# 1) Import libraries:` complétée avec les imports des Tasks 3 à 6 |
| 5 | ANOVA, groupe "unknown" | Garder les 4 groupes d'education (cohérent avec Task 1.3) |
| 6 | Tukey | Oui, en section "(bonus)" après l'ANOVA |
| 7 | Affichage Chi-square | f-strings arrondis de l'Exemple 1 du cours (`{chi2:.3f}`, `{p:.3f}`), pas le print simple de l'Exemple 2 |
| 8 | Taux par statut marital | Boucle avec filtre booléen et `value_counts(normalize=True)` |
| 9 | Variables catégorielles (Tasks 5 et 6) | "Numériques seulement" : pas de one-hot encoding malgré l'énoncé, car le cours n'en contient pas. `select_dtypes(include=['number'])`. `y` reste en texte 'yes' / 'no' |
| 10 | Justification dans le notebook | Une phrase courte par task ("As in the course, we keep the numerical predictors (select_dtypes)."), sans mention de l'écart avec l'énoncé |
| 11 | train_test_split | `test_size=1/3, random_state=0` (chapitre Train/Split) pour les Tasks 5 et 6, pas `test_size=0.2` du QCM |
| 12 | r² | `regressor.score(...)` sur train et test, pas `r2_score` |
| 13 | Graphe Task 5 | Oui, en "(bonus)" : nuage valeurs réelles / prédites sur le test |
| 14 | Bonus Task 5 | Oui : balance moyenne par catégorie (groupby) pour job, marital, education, housing, loan |
| 15 | Convergence logistique | `LogisticRegression(solver = 'newton-cg')`, pas `StandardScaler`, pas le modèle par défaut avec son ConvergenceWarning |
| 16 | Évaluation logistique | Matrice de confusion et classification report sur le test seulement |
| 17 | Modèle sans `duration` | Non. Le piège de `duration` est discuté dans le texte |
| 18 | Étape Prediction Task 6 | Oui, en "(bonus)" : `predict_proba` et `predict` sur `X_test.head()` |
| 19 | Bonus Task 6 | Oui : crosstab + Chi-square de job, education, housing, loan, poutcome avec y |
| 20 | Slides | `.pptx` sobre en anglais, exactement 7 slides (une par thème de l'énoncé), fond blanc et bleu foncé. Remplacé par la décision 21 |
| 21 | Nouveau diaporama | `GROUP_9_Final_Project_Presentation_v2.pptx`, construit sur `powerpoint_template.pptx` (Slidesgo, Pierre a un compte Premium : pas de slide Thanks). Captures des sorties du notebook au lieu de tableaux retapés, icônes du template, pas de pied de page ni de numéro, pas de gros rectangles. L'ancien `.pptx` est gardé hors du zip |
| 22 | Noms | Sur la slide 1, pas de page de garde : exactement 7 slides |
| 23 | Task 5 | Section 5.7 "Marketing reading" remise dans le notebook (3 puces, coefficients et r² seulement) |
| 24 | Captures | Sorties seulement, sans le code |

Changements faits par Pierre dans le notebook le 7 décembre au soir : sections 5.6 (moyennes par catégorie) et 6.6 (predict_proba) supprimées ; Chi-square affiché avec des `print` simples (décision 7 abandonnée) ; modèle logistique revenu à `LogisticRegression()` (décision 15 abandonnée), ce qui affiche un ConvergenceWarning et donne previous 0.1156 et campaign -0.1591 alors que le texte de la 6.5 cite 0.117 et -0.158.

Si la décision 9 change : remplacer la ligne `select_dtypes` par `pd.get_dummies(X, drop_first=True, dtype=int)` dans les Tasks 5 et 6, puis réécrire les interprétations et les slides 5 à 7.

## Rendu

- Date limite : 10 décembre 2026, 23h59, sur Blackboard, un zip par groupe.
- Fichiers dans `PYTHON_MIDTERME/10_Decembre/` : `GROUP_9_Final_Project.ipynb` (106 cellules dont 45 de code, Tasks 1 à 6), `GROUP_9_Final_Project_Presentation_v2.pptx` (7 slides), `GROUP_9_Final_Project.zip` (ces deux fichiers). `GROUP_9_Final_Project_Presentation.pptx` (ancienne version) et `powerpoint_template.pptx` restent dans le dossier, hors du zip.
- La peer evaluation form est individuelle et n'est pas dans le zip.
- Si le notebook ou les slides sont modifiés, refaire le zip : il ne se met pas à jour tout seul.
- Les captures et les chiffres des slides viennent des sorties du notebook. Si le notebook change, refaire les captures et le diaporama (scripts `shots.py`, `crop_lines.py` et `build_deck2.py` du scratchpad de la session du 7 décembre ; le scratchpad peut avoir été vidé).
