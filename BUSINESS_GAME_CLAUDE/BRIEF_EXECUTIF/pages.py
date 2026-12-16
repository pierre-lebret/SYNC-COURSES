# -*- coding: utf-8 -*-
"""Contenu des pages du brief.

Mini-balisage : [[réf]] = référence manuel ou écran, {C} = calcul, {H} = hypothèse,
@@NOM@@ = graphique de charts.py. Les nombres sont écrits au format français.
"""


def hb(label, value, pct, cls="", note=""):
    n = f" <small>{note}</small>" if note else ""
    bar = f'<div class="hb-b {cls}" style="width:{pct:.1f}%"></div>' if pct > 0 else ""
    return (f'<div class="hb"><div class="hb-l">{label}</div><div class="hb-t">{bar}'
            f'<span class="hb-v">{value}{n}</span></div></div>')


def heat_cell(v, lo=0.815, hi=1.224):
    a = 0.06 + 0.42 * (v - lo) / (hi - lo)
    txt = f"{v:.3f}".replace(".", ",")
    return f'<td class="r" style="background:rgba(37,125,224,{a:.2f})">{txt}</td>'


# ---------------------------------------------------------------- page 1
P_COVER = r"""
<div class="band">
  <div class="eyebrow">MIRAGE BUSINESS GAME · EDHEC BBA4 · 16 AU 18 DÉCEMBRE 2026</div>
  <h1>Ce qu'il faut savoir<br>avant de décider</h1>
  <p class="sub">Brief exécutif : la firme en P0, ses marchés, les règles qui pèsent sur chaque décision et les contrôles pour vérifier un calcul. Univers 33, Team 05.</p>
  <div class="meta"><span>Sources : manuel Mirage 2026-2027 (165 pages), écrans de résultats P-3 à P0, fiches AI_CONTEXT</span><span>Règles à jour au 16/12/2026 : aucune annonce en jeu enregistrée</span></div>
</div>
<div><h2 style="margin:0 0 7px">Dix constats pour démarrer</h2>
<div class="ten">
  <div><div class="n">1</div><div><b>Cinq firmes identiques au départ</b><span class="x">Même situation commerciale, financière et industrielle en P0, mêmes politiques jusqu'ici. L'entente tacite est désormais interdite. [[Introduction p.4 ; §1.1 p.11]]</span></div></div>
  <div><div class="n">2</div><div><b>La firme démarre à découvert</b><span class="x">Cash 0, overdraft 702 K€, facturé au double du taux court terme : 2 × 24 % = 48 % l'an au taux du memo P0. [[screen Balance Sheet, P0, p.130 ; §5.2.2.2.3 p.50]]</span></div></div>
  <div><div class="n">3</div><div><b>Les stocks font 47 % de l'actif</b><span class="x">17 841 K€. B-MR a 4,6 trimestres de ventes en stock, la matière S 8,8 trimestres de consommation, et 2 000 KU de S arrivent encore en P1. {C} pages 3 et 8</span></div></div>
  <div><div class="n">4</div><div><b>A-TO porte le résultat</b><span class="x">+1,60 € par unité vendue, soit 748 K€ en P0. B-MR est à −0,16 € par unité. [[screen Profit/Product, P0, p.132]]</span></div></div>
  <div><div class="n">5</div><div><b>L'escompte client coûte plus que le bénéfice</b><span class="x">À 7,5 %, il a coûté 326 K€ en P0, pour un Profit period de 254 K€. {C} page 10</span></div></div>
  <div><div class="n">6</div><div><b>Les dividendes ont dépassé les résultats</b><span class="x">1 300 K€ versés en quatre trimestres pour un résultat cumulé de −201 K€. L'action est passée de 33,60 € à 26,76 €. {C} page 3</span></div></div>
  <div><div class="n">7</div><div><b>L'inflation accélère</b><span class="x">Indice des prix : +3 %, +4 %, +5 % puis +6 % par trimestre. Les coûts indexés et les salaires suivent sans décision. {C} page 6</span></div></div>
  <div><div class="n">8</div><div><b>Deux saisons opposées</b><span class="x">A se vend surtout au 1er trimestre (P1, P5) et peu au 3e (P3, P7). B a la saison inverse. Au 3e trimestre, 21 % des ouvriers sont en congé. [[§1.2.2.1 p.12 ; §1.3.2.1 p.13 ; §4.7 p.43]]</span></div></div>
  <div><div class="n">9</div><div><b>Presque tout arrive un trimestre plus tard</b><span class="x">Machine neuve, emprunt long terme, vendeur formé, paiement des clients : décidé en P1, effectif en P2. [[Appendix 2 p.81-82]]</span></div></div>
  <div><div class="n">10</div><div><b>Sept sujets absents du manuel</b><span class="x">Produit C, R&amp;D, décisions 87 et 88, CSR, actions, OPA, sous-traitance. Ce qui est annoncé en jeu prime sur tout le reste. Page 13</span></div></div>
</div></div>
<div class="g2">
  <div class="card tint">
    <p class="ct">Comment lire ce document</p>
    <ul class="b">
      <li><b>Un fait</b> vient du manuel ou d'un écran et porte sa référence : [[§3.4.2.2 p.33]] pour le manuel, [[screen Stocks, P0, p.133]] pour un écran. Les pages sont celles imprimées dans le manuel.</li>
      <li>{C} Un chiffre calculé pour ce brief. La formule et les entrées sont données pour refaire l'opération.</li>
      <li>{H} Une lecture ou une supposition, à confirmer en jeu avant de s'appuyer dessus.</li>
      <li>Vocabulaire du jeu en anglais, comme à l'écran. P-3 à P0 : l'historique. P1 à P8 : le jeu. K€ : milliers d'euros. KU : milliers d'unités.</li>
    </ul>
  </div>
  <div class="card tint">
    <p class="ct">Quand deux sources se contredisent</p>
    <ol class="n">
      <li>Information reçue en jeu : memo, message, écran de résultats, animateur, conférence.</li>
      <li>Feuille de décision (p.92-96), Appendix 2, écrans de résultats.</li>
      <li>Texte des chapitres 1 à 7, Appendix 3.</li>
      <li>Appendix 1.</li>
      <li>Index analytique.</li>
    </ol>
    <p class="note" style="margin-top:4px">Convention de travail du dossier. Le manuel ne fixe lui-même que le premier niveau [[Introduction p.6 ; p.91]]. Ce brief a été produit avec une IA à partir des fiches du dossier : le Strategic Audit doit rester un travail original et tout usage d'IA y être documenté [[2026- Strategic Audit and Planning.pdf, p.2]].</p>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 2
P_CADRE = r"""
<div><div class="days">
  <div class="day"><h3>Mercredi 16 décembre</h3>
    <div class="ev"><span class="h">9h00</span><span class="w">Présentation générale</span></div>
    <div class="ev d"><span class="h">12h00</span><span class="w"><span class="pill t">DE1</span>décision test</span></div>
    <div class="ev d"><span class="h">15h00</span><span class="w"><span class="pill t">DE2</span>décision test</span></div>
    <div class="ev"><span class="h">15h30</span><span class="w">Diagnostic, plan stratégique, objectifs</span></div>
    <div class="ev d"><span class="h">17h30</span><span class="w"><span class="pill">D1</span>première décision officielle</span></div>
    <div class="ev d"><span class="h">18h00</span><span class="w">Strategic Audit and Planning à remettre</span></div>
    <div class="ev"><span class="h">18h00</span><span class="w">Débriefing, questions</span></div>
  </div>
  <div class="day"><h3>Jeudi 17 décembre</h3>
    <div class="ev"><span class="h">9h00</span><span class="w">Envoi des formulaires diagnostic et objectifs s'ils ont changé</span></div>
    <div class="ev d"><span class="h">10h30</span><span class="w"><span class="pill">D2</span><span class="pill c">conf.</span>Forecast the sales</span></div>
    <div class="ev d"><span class="h">12h30</span><span class="w"><span class="pill">D3</span></span></div>
    <div class="ev"><span class="h">13h45</span><span class="w"><span class="pill c">conf.</span>Forecast the product cost</span></div>
    <div class="ev d"><span class="h">16h00</span><span class="w"><span class="pill">D4</span>fin de l'année 1</span></div>
    <div class="ev d"><span class="h">17h30</span><span class="w"><span class="pill">D5</span><span class="pill c">conf.</span>Subcontract</span></div>
  </div>
  <div class="day"><h3>Vendredi 18 décembre</h3>
    <div class="ev d"><span class="h">9h00</span><span class="w"><span class="pill">D6</span><span class="pill c">conf.</span>Take-over bids rules</span></div>
    <div class="ev d"><span class="h">10h30</span><span class="w"><span class="pill">D7</span></span></div>
    <div class="ev d"><span class="h">12h00</span><span class="w"><span class="pill">D8</span>fin de l'année 2</span></div>
    <div class="ev"><span class="h">14h30</span><span class="w">Présentation, 10 minutes par firme</span></div>
    <div class="ev"><span class="h">15h45</span><span class="w">Synthèse et remise des prix</span></div>
  </div>
</div>
<div class="src" style="margin-top:4px">Source : planning de l'équipe [[02 - PLANNING.md]]. Les heures sont celles du dépôt des décisions. Un univers compte 5 firmes, plus de 70 décisions par période [[05 - Assemblé Général… .md]].</div></div>

<div class="g64">
  <div class="card">
    <p class="ct">La note : moitié classement, moitié travail d'analyse</p>
    <div class="seg" style="height:26px">
      <div class="c1" style="flex:50">50 % Performance note</div>
      <div class="c2" style="flex:15">15 %</div>
      <div class="c3" style="flex:15">15 %</div>
      <div class="c4" style="flex:15">15 %</div>
      <div class="c5" style="flex:5;padding:0"></div>
    </div>
    <div class="lgd"><span><i class="l1"></i>Performance note, automatique</span><span><i class="l2"></i>Strategic analysis</span><span><i class="l3"></i>Quality of debriefing</span><span><i class="l4"></i>Implication and involvement</span><span><i class="l5"></i>Results evolution 5 %, automatique</span></div>
    <p style="margin-top:5px">Le manuel précise que l'évaluation porte sur « the situation of the firm at the end of the game, employment plans, marketing, production tools, strategy, finance » et sur la comparaison avec « the target goals you had set for yourself » [[Introduction p.5]].</p>
    <p class="src">Pondérations : présentation du jeu [[05 - Assemblé Général… .md]]. La formule de la Performance note n'est pas documentée.</p>
  </div>
  <div class="card key">
    <p class="ct">Strategic Audit and Planning</p>
    <ul class="b">
      <li>Un document par équipe, <b>4 pages au plus</b>, remis sur la plateforme en fin de jour 1 (18h00 dans la to-do).</li>
      <li>Structure proposée : audit, objectifs chiffrés, moyens et calendrier sur 8 trimestres.</li>
      <li>Il sert ensuite à comparer résultats et plan.</li>
      <li>Travail original, tout usage d'IA documenté.</li>
    </ul>
    <p class="src">[[2026- Strategic Audit and Planning.pdf, p.1-2 ; 04 - TODO LIST.md]]</p>
  </div>
</div>

<div class="card">
  <p class="ct">Le calendrier des huit périodes <small>ce qui est déjà daté par le manuel</small></p>
  <table class="cal">
    <tr><th class="y"></th><th>P1</th><th>P2</th><th>P3</th><th>P4</th><th>P5</th><th>P6</th><th>P7</th><th>P8</th></tr>
    <tr><th class="y">Décision, trimestre</th><td>D1 · T1</td><td>D2 · T2</td><td>D3 · T3</td><td>D4 · T4</td><td>D5 · T1</td><td>D6 · T2</td><td>D7 · T3</td><td>D8 · T4</td></tr>
    <tr><th class="y">Ventes de A dans l'année {C}</th><td class="hi">≈ 30 %</td><td>≈ 25 %</td><td class="lo">≈ 20 %</td><td>≈ 25 %</td><td class="hi">≈ 30 %</td><td>≈ 25 %</td><td class="lo">≈ 20 %</td><td>≈ 25 %</td></tr>
    <tr><th class="y">Saison de B</th><td class="lo">creux</td><td></td><td class="hi">pic</td><td></td><td class="lo">creux</td><td></td><td class="hi">pic</td><td></td></tr>
    <tr><th class="y">Congés payés des ouvriers</th><td>3,5 %</td><td>4 %</td><td class="al"><b>21 %</b></td><td>≈ 4,5 %</td><td>3,5 %</td><td>4 %</td><td class="al"><b>21 %</b></td><td>≈ 4,5 %</td></tr>
    <tr><th class="y">Départs en retraite</th><td class="al">20 ouvriers</td><td></td><td class="al">20 ouvriers</td><td></td><td class="al">20 ouvriers</td><td></td><td class="al">20 ouvriers</td><td></td></tr>
    <tr><th class="y">Événements datés</th>
      <td class="ev2">Impôt à 34 %. 2 000 KU de S livrées. Actions interdites.</td>
      <td class="ev2">FIN007 module les taux. Actions interdites.</td>
      <td class="ev2">Actions : « should be starting ».</td>
      <td class="ev2">Fin d'exercice. Comptes de toutes les firmes publiés.</td>
      <td class="ev2"></td>
      <td class="ev2">Sous-traitance : règles connues {h}</td>
      <td class="ev2">OPA : règles connues {h}</td>
      <td class="ev2">Fin d'exercice. Comptes publiés.</td></tr>
  </table>
  <p class="src">Saison de A : part moyenne de chaque trimestre dans les ventes annuelles, années P-11 à P0 {C} (29,7 %, 25,3 %, 19,9 %, 25,1 %) [[§1.2.2.1 p.12]]. B : saison opposée à A, amplitude « not really well known » [[§1.3.2.1 p.13]]. Congés [[§4.7 p.43]]. Retraites [[§3.3.2.2.2 p.31]]. Impôt [[§6.1.1.5.3 p.61]]. FIN007 [[§5.2.2 p.48]]. Actions [[§5.3.2 p.53-54]]. Comptes annuels [[§7.1 p.74]]. Sous-traitance et OPA : dates déduites des conférences du planning.</p>
</div>

<div class="g2">
  <div class="card tint">
    <p class="ct">Ce que le manuel demande aux dirigeants</p>
    <ul class="b">
      <li>« Striving for economic profitability is the obvious objective », avec une mission votée : rémunérer les actionnaires, veiller aux salariés, « quality and originality at a fair price », stratégie environnementale ambitieuse [[Introduction p.4-5]].</li>
      <li>La simulation « exaggerates certain factors and attenuates others » : vérifier comment le jeu modélise une chose avant d'appliquer une intuition du monde réel [[Introduction p.5]].</li>
    </ul>
  </div>
  <div class="card warn">
    <p class="ct">Les deux tours d'essai</p>
    <ul class="b">
      <li>Le manuel ne dit pas si le jeu repart de P0 pour D1 ni si DE1 et DE2 comptent. Question 5 à l'animateur.</li>
      <li>{H} Si le jeu repart de P0, les tests sont le seul endroit où mesurer sans risque la réaction du marché à un prix, une promotion ou une publicité. Le manuel ne donne aucune élasticité chiffrée.</li>
    </ul>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 3
P_FIRME = (r"""
<div><div class="g4">
  <div class="kpi"><div class="l">Sales, exclusive of tax</div><div class="v">11 576 <small>K€</small></div><div class="s">9 662 en P-1, 10 176 en P-3</div></div>
  <div class="kpi"><div class="l">Profit period</div><div class="v">254 <small>K€</small></div><div class="s">P-3 : 18 · P-2 : −305 · P-1 : −168</div></div>
  <div class="kpi"><div class="l">Net equity</div><div class="v">25 382 <small>K€</small></div><div class="s">67,01 % du total du bilan</div></div>
  <div class="kpi"><div class="l">Cash · Overdraft</div><div class="v">0 · 702 <small>K€</small></div><div class="s">Net cash 147 K€ fin P-1</div></div>
  <div class="kpi"><div class="l">Long term debt</div><div class="v">4 900 <small>K€</small></div><div class="s">prêt exceptionnel à 10 % et prêt de 2 000 K€ à 18 %</div></div>
  <div class="kpi"><div class="l">Share price</div><div class="v">26,76 <small>€</small></div><div class="s">750 000 actions de 20 € de nominal</div></div>
  <div class="kpi"><div class="l">Personnel</div><div class="v">560 <small>ouvriers</small></div><div class="s">47 vendeurs : 35 en TO, 12 en MR</div></div>
  <div class="kpi"><div class="l">Machines M1</div><div class="v">18 <small>machines</small></div><div class="s">617 310 U par trimestre, 17 en service en P0</div></div>
</div>
<div class="src" style="margin-top:4px">Valeurs de fin P0 : [[screens Income Statement p.129, Balance Sheet p.130, Cash situation p.131, General Infos p.133, Messages p.134, Stock Market p.135]] ; [[§4.1.1 p.39 ; §5.1.1.1.1 p.46 ; §5.2.2.1.1 p.48-49]].</div></div>

<div class="g2">
  <div class="card">
    <p class="ct">Résultat de la période et dividendes versés <small>K€</small></p>
    <div class="lgd" style="margin-bottom:2px"><span><i class="l1"></i>Profit ou Loss period</span><span><i class="l2"></i>Dividends (décision 105)</span></div>
    @@RESULT_DIV@@
    <p class="note">{C} Sur quatre trimestres : résultat cumulé 18 − 305 − 168 + 254 = −201 K€, dividendes 300 + 400 + 400 + 200 = 1 300 K€. Les réserves passent de 11 582 à 10 128 K€.</p>
    <p class="src">[[screens Income Statement p.102-129, Cash situation p.104-131, Detail of Balance Sheet p.104-131]]</p>
  </div>
  <div class="card">
    <p class="ct">Cours de l'action en fin de période <small>€</small></p>
    <div class="lgd" style="margin-bottom:2px"><span><i class="l1"></i>Price T, identique pour les 5 firmes</span></div>
    @@SHARE@@
    <p class="note">{C} −20,4 % en quatre trimestres (26,76 / 33,60). Le cours dépend de la valeur réelle de la firme, des résultats passés, des dividendes et de l'offre et la demande [[§5.1.1.1.2 p.46]].</p>
    <p class="src">[[screen Stock Market p.108-135]]</p>
  </div>
</div>

<div class="g64">
  <div class="card">
    <p class="ct">Le bilan de fin P0 <small>K€, total 37 877</small></p>
    <div style="--lw:168px">
      <div class="note" style="font-weight:600;color:#0e3d7e;margin:1px 0">Actif</div>
""" + hb("Finished goods in stock", "11 557", 11557 / 25382 * 66, "", "31 %")
    + hb("Accounts receivable", "11 076", 11076 / 25382 * 66, "", "29 %")
    + hb("Fixed assets", "8 960", 8960 / 25382 * 66, "", "24 %")
    + hb("Raw materials in stock", "6 284", 6284 / 25382 * 66, "", "17 %")
    + hb("Cash", "0", 0, "")
    + r"""<div class="note" style="font-weight:600;color:#0e3d7e;margin:4px 0 1px">Passif</div>"""
    + hb("Net equity", "25 382", 66, "", "67 %")
    + hb("Accounts payable, tax and social debts", "6 892", 6892 / 25382 * 66, "", "18 %")
    + hb("Long term debt", "4 900", 4900 / 25382 * 66, "", "13 %")
    + hb("Overdraft", "702", 702 / 25382 * 66, "", "2 %")
    + r"""
    </div>
    <p class="note" style="margin-top:4px">{C} Stocks = 11 557 + 6 284 = 17 841 K€, soit 47 % de l'actif. Avec les créances, l'actif circulant fait 76 % du bilan (28 917 K€). Parts en % du total du bilan.</p>
    <p class="src">[[screen Balance Sheet, P0, p.130]]</p>
  </div>
  <div class="card">
    <p class="ct">Quatre trimestres d'historique</p>
    <table class="t tight">
      <tr><th></th><th class="r">P-3</th><th class="r">P-2</th><th class="r">P-1</th><th class="r">P0</th></tr>
      <tr><td>Sales (K€)</td><td class="r">10 176</td><td class="r">9 476</td><td class="r">9 662</td><td class="r">11 576</td></tr>
      <tr><td>Résultat (K€)</td><td class="r">18</td><td class="r neg">−305</td><td class="r neg">−168</td><td class="r">254</td></tr>
      <tr><td>Ventes A-TO (KU)</td><td class="r">568</td><td class="r">506</td><td class="r">385</td><td class="r">467</td></tr>
      <tr><td>Ventes B-MR (KU)</td><td class="r">0</td><td class="r">20</td><td class="r">107</td><td class="r">94</td></tr>
      <tr><td>Production (KU)</td><td class="r">470</td><td class="r">575</td><td class="r">410</td><td class="r">540</td></tr>
      <tr><td>M1 en service</td><td class="r">15</td><td class="r">18</td><td class="r">13</td><td class="r">17</td></tr>
      <tr><td>Stock final PF (KU)</td><td class="r">915</td><td class="r">964</td><td class="r">883</td><td class="r">862</td></tr>
      <tr><td>Stock matières (K€)</td><td class="r">1 820</td><td class="r">2 830</td><td class="r">4 790</td><td class="r">6 284</td></tr>
      <tr><td>Cash (K€)</td><td class="r">502</td><td class="r">414</td><td class="r">147</td><td class="r">0</td></tr>
    </table>
    <p class="note" style="margin-top:4px">Le stock de matières a été multiplié par 3,5 pendant que la trésorerie tombait à zéro {C} (6 284 / 1 820).</p>
    <p class="src">[[screens Income Statement, Stocks, General Infos, Balance Sheet, p.102-133]]</p>
  </div>
</div>

<div class="card tint">
  <p class="ct">Ce que le manuel dit de ce point de départ</p>
  <div class="g3">
    <p>En P0 la firme « had a free cash flow which was negative » et a eu recours au découvert [[Appendix 3 note 2 p.83]].</p>
    <p>Les équipes gèrent la firme comme dirigeants salariés. Le capital est entre les mains du public, aucun actionnaire significatif [[Introduction p.4]].</p>
    <p>Un prêt de 1 480 K€ accordé en P-5 à une société étrangère rapporte 2 % par trimestre. Il n'est pas remboursable avant 4 ans [[§6.2.1.2 p.63]].</p>
  </div>
</div>
""")

# ---------------------------------------------------------------- page 4
P_MARCHES = r"""
<div><table class="mx">
  <tr><th class="side"></th>
    <th>Produit A<small>5 unités de matière · machines M1 · produit ancien, qualité jugée bonne</small></th>
    <th>Produit B<small>7 unités de matière · machines M1, mêmes temps machine et main-d'œuvre que A</small></th>
    <th>Produit C<small>10 unités de matière · machines M2 · pas encore fabricable, R&amp;D exigée</small></th></tr>
  <tr><th class="side">TO<small>détaillants spécialisés, ≈ 6 000 points de vente</small></th>
    <td class="on"><div class="who">La firme</div><div class="mxv">20,60 € <small>· 467 154 U</small></div><div class="who imp" style="margin-top:3px">Imports</div><div>17,81 € · 244 608 U</div></td>
    <td class="off"><div class="who none">Firme absente</div><div class="who imp" style="margin-top:3px">Imports</div><div>19,89 € · 73 500 U</div></td>
    <td class="off"><div class="who none">Firme absente</div><div class="who imp" style="margin-top:3px">Imports</div><div>31,22 € · 13 860 U</div></td></tr>
  <tr><th class="side">MR<small>supermarchés, couverture complète</small></th>
    <td class="off"><div class="who none">Firme absente</div><div class="who imp" style="margin-top:3px">Imports</div><div>16,19 € · 61 152 U</div><div class="note" style="margin-top:2px">A « could be launched immediately » en MR [[§1.3.1 p.13]]</div></td>
    <td class="on"><div class="who">La firme, depuis P-2</div><div class="mxv">20,83 € net <small>· 93 722 U</small></div><div class="note">catalogue 22,40 €, remise 7 %</div><div class="who imp" style="margin-top:3px">Imports</div><div>17,35 € · 136 500 U</div></td>
    <td class="off"><div class="who none">Firme absente</div><div class="who imp" style="margin-top:3px">Imports</div><div>28,91 € · 9 240 U</div></td></tr>
</table>
<div class="src" style="margin-top:3px">Prix et ventes de P0 : TO Price, MR Net price [[screen Competition, P0, p.134]]. Produits [[§1.2.1 p.11-12 ; §1.3.2 p.13]]. La présentation du jeu parle de T-shirt, pull et veste ; le manuel ne précise pas la nature des produits [[§1.1 p.11]].</div></div>

<div class="g64">
  <div class="card">
    <p class="ct">Ventes de A en TO sur douze trimestres <small>milliers d'unités</small></p>
    <div class="lgd" style="margin-bottom:1px"><span><i class="l1"></i>1er trimestre</span><span><i class="l1l"></i>autres trimestres</span></div>
    @@SEASON@@
    <p class="note">{C} Le 1er trimestre vaut 1,22 à 1,26 fois le 4e trimestre qui le précède (532 / 436, 568 / 451). Ventes annuelles +4,7 % puis +8,2 %. Jusqu'ici les cinq firmes avaient la même politique : ces ratios ne garantissent rien pour P1.</p>
    <p class="src">[[§1.2.2.1 p.12]]. B : effet saisonnier opposé à A, amplitude mal connue. C : même saison que A [[§1.3.2 p.13]].</p>
  </div>
  <div class="col">
    <div class="card">
      <p class="ct">Parts de marché en P0 {C}</p>
      <div class="note">A en TO · 2 580 378 U vendues</div>
      <div class="seg"><div class="c1" style="flex:18.1">18,1 %</div><div class="cn" style="flex:72.4">72,4 %</div><div class="c2" style="flex:9.5;padding-left:3px">9,5</div></div>
      <div class="note" style="margin-top:4px">B en MR · 605 110 U vendues</div>
      <div class="seg"><div class="c1" style="flex:15.5">15,5 %</div><div class="cn" style="flex:61.9">61,9 %</div><div class="c2" style="flex:22.6">22,6 %</div></div>
      <div class="lgd"><span><i class="l1"></i>La firme</span><span><i class="ln"></i>4 autres firmes</span><span><i class="l2"></i>Imports</span></div>
      <p class="src">Part = ventes de la firme / (5 × ventes de la firme + imports) [[screen Competition, P0, p.134]]</p>
    </div>
    <div class="card tint grow">
      <p class="ct">Taille des marchés</p>
      <ul class="b">
        <li>A : « some fifteen million pieces » par an, tous canaux, avec une forte incertitude. Marge d'erreur globale « around 25% ».</li>
        <li>B peut dépasser la moitié du potentiel de A. C : « much lower than half of B ».</li>
        <li>{C} A vendu de P-3 à P0 : 5 × 1 926 509 + 995 652 d'imports = 10,6 millions d'unités.</li>
      </ul>
      <p class="src">[[§1.3.3 p.13-14 ; screen Competition p.107-134]]</p>
    </div>
  </div>
</div>

<div class="card">
  <p class="ct">Les règles du jeu commercial</p>
  <div class="g2">
    <ul class="b">
      <li><b>Un seul prix catalogue</b> par produit pour TO et MR. Seule une remise justifiée, en MR, peut les différencier [[§2.2.1 p.20]].</li>
      <li><b>Un produit fabriqué pour un canal ne se vend que sur ce canal</b>, emballage oblige [[§1.3.1 p.13]].</li>
      <li><b>Pas de refus de vente</b> : tout ce qui est en stock pour un canal est mis en vente. On reste libre de ne pas fabriquer [[§2.2.3 p.21]].</li>
      <li><b>Lancement</b> : la demande est « probably by half » la première période d'un couple produit-canal, puis redevient normale [[§2.5 p.23]].</li>
      <li><b>Marges des distributeurs</b> : TO revend environ 2 fois son prix d'achat HT, MR environ 1,5 fois son prix net [[§1.1 p.11]].</li>
    </ul>
    <ul class="b">
      <li><b>Conflit de canaux</b> : les détaillants TO menacent de représailles si un même produit va en MR. Résultat imprévisible selon le manuel [[§1.3.1 p.13]].</li>
      <li><b>Rupture de stock</b> : les clients vont chez un concurrent et « do not always return » [[§5.2.1.1 p.48]].</li>
      <li><b>Reports de demande</b> : produit absent ou en rupture, l'acheteur change de marque, de produit, de canal, ou renonce [[§2.9.2 p.24-25]].</li>
      <li><b>Imports</b> : en supermarché, des produits bon marché, de qualité moyenne, sans marque installée. Tarifs douaniers et quotas protègent les firmes locales en début de jeu [[§1.3.1 p.12 ; §1.4 p.14 ; Introduction p.6]].</li>
      <li><b>Vendre à perte</b> est permis au fabricant, pas au distributeur [[§2.2.5 p.21]].</li>
    </ul>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 5
P_LEVIERS = r"""
<div class="card">
  <p class="ct">Huit leviers, ce que le manuel en dit <small>valeurs de P0 : A-TO puis B-MR</small></p>
  <table class="t">
    <tr><th style="width:15%">Levier</th><th style="width:14%">Décisions</th><th style="width:12%">En P0</th><th>Effet décrit par le manuel</th></tr>
    <tr><td class="k">Prix catalogue</td><td><span class="dn">11</span> <span class="dn">21</span> <span class="dn">31</span> <span class="dn">41</span> <span class="dn">51</span> <span class="dn">61</span></td><td>20,60 € · 22,40 €</td><td>Élasticité différente selon le produit et le canal. Le prix a une rémanence. Une politique erratique, ou incohérente avec la qualité, nuit à court et à long terme [[§2.2.6 p.21-22]].</td></tr>
    <tr><td class="k">Remise MR</td><td><span class="dn">22</span> <span class="dn">42</span> <span class="dn">62</span></td><td>7,00 % sur B</td><td>Attendue par les supermarchés, sans plafond légal. Les détaillants TO surveillent son niveau. Une remise additionnelle d'environ 1 % par 100 000 U vendues s'ajoute automatiquement [[§2.2.1 p.20 ; §2.2.2 p.21]].</td></tr>
    <tr><td class="k">Promotion</td><td><span class="dn">12</span> <span class="dn">23</span> <span class="dn">32</span> <span class="dn">43</span> <span class="dn">52</span> <span class="dn">63</span></td><td>0,30 € · 0,80 € par U</td><td>Budget par unité vendue, « whose importance is great for the MR channel ». Coût connu après coup, décaissé en totalité, sans TVA. Rémanence non établie [[§2.4 p.22]].</td></tr>
    <tr><td class="k">Publicité</td><td><span class="dn">78</span> TO <span class="dn">79</span> MR</td><td>400 K€ · 0</td><td>Publicité de marque, pas de produit. Effet surtout sur la période, en partie sur la suivante. Pression restée faible, « high potential » [[§2.3 p.22]].</td></tr>
    <tr><td class="k">Qualité</td><td><span class="dn">14</span> <span class="dn">25</span> <span class="dn">34</span> <span class="dn">45</span> <span class="dn">54</span> <span class="dn">65</span></td><td>100 % · 50 % de N</td><td>Affichée sur l'étiquette. Une partie de l'image de qualité se reporte sur la période suivante. Pas plus de 10 points d'écart par période [[§2.6.1 p.23 ; §3.2.2.2 p.27-28]].</td></tr>
    <tr><td class="k">Recycled packaging</td><td><span class="dn">15</span> <span class="dn">26</span> <span class="dn">35</span> <span class="dn">46</span> <span class="dn">55</span> <span class="dn">66</span></td><td>NO · NO</td><td>Coût : 2 % du prix net. Les fournisseurs annoncent au moins +10 % de ventes, « the impact is not guaranteed ». Effet incomplet la période de lancement, report partiel sur deux périodes après l'arrêt [[§2.6 p.23]].</td></tr>
    <tr><td class="k">Vendeurs</td><td><span class="dn">71</span> TO <span class="dn">75</span> MR</td><td>35 · 12</td><td>En TO, leurs visites « play an important part in the placement and the size of the orders ». Pas de quotas, même rendement pour tous une fois opérationnels [[§1.2.2.1 p.12 ; §2.1.1 p.18]].</td></tr>
    <tr><td class="k">Commission, bonus</td><td><span class="dn">72</span> TO <span class="dn">76</span> MR</td><td>0,50 % · 600 €</td><td>Un écart de rémunération avec les concurrents peut réduire l'activité des vendeurs ou provoquer des démissions. Un bonus régulier finit par être vu comme du salaire [[§2.1.2 p.18 ; §2.1.2.3 p.19]].</td></tr>
  </table>
</div>

<div class="g3">
  <div class="card warn">
    <p class="ct">Aucune élasticité n'est chiffrée</p>
    <p>Le manuel dit que chaque levier agit, différemment selon le produit et le canal, sans jamais donner de valeur [[§2.2.6 p.21 ; §2.3.1 p.22 ; §2.4.3 p.22 ; §2.6.1 p.23]].</p>
    <p>Tout chiffre du type « +10 % de publicité = +x % de ventes » est donc une hypothèse à tester, pas une règle.</p>
  </div>
  <div class="card tint">
    <p class="ct">L'image se construit lentement</p>
    <p>Elle vient de l'ensemble des décisions de prix, publicité, promotion et qualité, et de leur stabilité. « An image takes time to build but seconds to break » [[§2.8 p.24]].</p>
    <p>La grande distribution réagit plus vite que les acheteurs finaux.</p>
  </div>
  <div class="card calc">
    <p class="ct">La remise MR réelle {C}</p>
    <p>Prix net = prix catalogue × (1 − remise décidée − remise additionnelle).</p>
    <p>P-1 : 21,40 € donne 19,80 € net, soit 7,5 % pour 6,5 % décidés (106 854 U). P0 : 22,40 € donne 20,83 €, soit 7,0 % exactement (93 722 U, sous 100 000).</p>
    <p class="src">[[screens Competition p.125, 134 ; Incomes p.121, 130]]</p>
  </div>
</div>

<div class="g46">
  <div class="card">
    <p class="ct">La force de vente</p>
    <table class="t tight">
      <tr><th></th><th>TO</th><th>MR</th></tr>
      <tr><td>Effectif P0</td><td>35</td><td>12</td></tr>
      <tr><td>Salaire fixe mensuel, valeur P-3</td><td>1 307,32 €</td><td>1,6 fois le fixe TO</td></tr>
      <tr><td>Variable</td><td>commission sur les ventes TO HT</td><td>bonus trimestriel, à redécider chaque période</td></tr>
      <tr><td>Salaire moyen P0</td><td>1 971 €</td><td>2 621 €</td></tr>
      <tr><td>Frais par trimestre, valeur P-3</td><td colspan="2">3 600 € de déplacement + 2 400 € de mission</td></tr>
    </table>
    <p class="note" style="margin-top:4px">Les vendeurs passent en moyenne 4 fois par an chez chaque détaillant. Encadrement : un Sales Manager, deux Regional Managers, un secrétariat. Embauche et licenciement : page 9.</p>
    <p class="src">[[§2.1.1 à §2.1.4 p.18-20 ; §1.2.2.1 p.12 ; screen General Infos, P0, p.133]]</p>
  </div>
  <div class="card">
    <p class="ct">Les études payantes <small>décisions 73 (A à D) et 74 (E à G), résultats avec ceux de la période</small></p>
    <table class="t tight">
      <tr><th>Code</th><th>Ce qu'elle apporte</th><th class="r">Coût P-3</th><th class="r">Coût P1 {C}</th></tr>
      <tr><td class="k">A</td><td>Effectifs et salaires des vendeurs concurrents</td><td class="r">10 000 €</td><td class="r">11 922 €</td></tr>
      <tr><td class="k">B</td><td>Qualité des produits concurrents</td><td class="r">10 000 €</td><td class="r">11 922 €</td></tr>
      <tr><td class="k">C</td><td>Budgets de publicité des concurrents</td><td class="r">2 000 €</td><td class="r">2 384 €</td></tr>
      <tr><td class="k">D</td><td>Poids relatif des variables du mix dans l'achat</td><td class="r">20 000 €</td><td class="r">23 844 €</td></tr>
      <tr><td class="k">E</td><td>Positionnement : deux cartes perceptuelles</td><td class="r">20 000 €</td><td class="r">23 844 €</td></tr>
      <tr><td class="k">F</td><td>Productivité de l'administration et de l'encadrement : une seule fois (page 9)</td><td class="r">500 000 €</td><td class="r">596 100 €</td></tr>
      <tr><td class="k">G</td><td>Parts de marché, ruptures de stock, marché réel, marché potentiel de la période suivante</td><td class="r">20 000 €</td><td class="r">23 844 €</td></tr>
    </table>
    <p class="note" style="margin-top:4px">Les prédécesseurs commandaient A, B, C à chaque période, jamais D, E, F, G. Sans étude, saisir « NO » : ne jamais laisser les cases vides. Gratuit à chaque période : prix, promotions et ventes de chaque concurrent et des imports, effectifs et salaires ouvriers des concurrents.</p>
    <p class="src">Coût P1 = coût P-3 × 119,22 / 100. [[§7.1 et §7.2 p.74-76 ; p.98]]</p>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 6
P_COUTS = r"""
<div class="g2">
  <div class="card">
    <p class="ct">Du prix au résultat, par unité vendue en P0 <small>€</small></p>
    <table class="t">
      <tr><th style="width:37%"></th><th class="r" style="width:11%">A-TO</th><th style="width:20%"></th><th class="r" style="width:12%">B-MR</th><th style="width:20%"></th></tr>
      <tr><td class="k">Sales / Market</td><td class="r"><b>20,60</b></td><td><div class="mb" style="width:93.6%"></div></td><td class="r"><b>20,83</b></td><td><div class="mb" style="width:94.7%"></div></td></tr>
      <tr><td>− Product costs</td><td class="r">12,83</td><td><div class="mb n" style="width:58.3%"></div></td><td class="r">13,98</td><td><div class="mb n" style="width:63.5%"></div></td></tr>
      <tr><td>− Marketing and selling</td><td class="r">2,80</td><td><div class="mb n" style="width:12.7%"></div></td><td class="r">3,64</td><td><div class="mb n" style="width:16.5%"></div></td></tr>
      <tr class="tot"><td>Margin / Market</td><td class="r">4,97</td><td><div class="mb" style="width:22.6%"></div></td><td class="r">3,21</td><td><div class="mb" style="width:14.6%"></div></td></tr>
      <tr><td>− Administ. Expenses</td><td class="r">3,37</td><td><div class="mb n" style="width:15.3%"></div></td><td class="r">3,37</td><td><div class="mb n" style="width:15.3%"></div></td></tr>
      <tr class="tot"><td>Operating Result</td><td class="r">+1,60</td><td><div class="mb" style="width:7.3%"></div></td><td class="r neg">−0,16</td><td><div class="mb neg" style="width:1%"></div></td></tr>
      <tr><td>Operating Res. (K€)</td><td class="r">748</td><td></td><td class="r neg">−15</td><td></td></tr>
    </table>
    <p class="note" style="margin-top:4px">Les frais administratifs sont répartis à l'unité vendue, au même montant pour tous les produits : 1 888 K€ / 560 876 U = 3,37 €. Plus de volume vendu fait baisser ce poste pour tout le monde.</p>
    <p class="src">[[screen Profit/Product, P0, p.132 ; §6.5.2.3 p.69]]</p>
  </div>
  <div class="card">
    <p class="ct">Coût de production d'une unité fabriquée en P0 <small>€</small></p>
    <div class="note">A-TO · 13,01 €</div>
    <div class="seg" style="width:91.1%"><div class="c1" style="flex:4.02">4,02</div><div class="c2" style="flex:5.97">5,97</div><div class="c3" style="flex:2.02">2,02</div><div class="c4" style="flex:.68;padding:0"></div><div class="c5" style="flex:.32;padding:0"></div></div>
    <div class="note" style="margin-top:3px">B-MR · 14,28 €</div>
    <div class="seg"><div class="c1" style="flex:5.29">5,29</div><div class="c2" style="flex:5.97">5,97</div><div class="c3" style="flex:2.02">2,02</div><div class="c4" style="flex:.68;padding:0"></div><div class="c5" style="flex:.32;padding:0"></div></div>
    <div class="lgd"><span><i class="l1"></i>Raw materials</span><span><i class="l2"></i>Direct labor</span><span><i class="l3"></i>Other direct costs</span><span><i class="l4"></i>Equipment depreciation 0,68</span><span><i class="l5"></i>Maintenance 0,32</span></div>
    <table class="t tight" style="margin-top:6px">
      <tr><th>Direct labor</th><th class="r">P-3</th><th class="r">P-2</th><th class="r">P-1</th><th class="r">P0</th></tr>
      <tr><td>Production (KU)</td><td class="r">470</td><td class="r">575</td><td class="r">410</td><td class="r">540</td></tr>
      <tr><td>Total (K€)</td><td class="r">2 832</td><td class="r">2 988</td><td class="r">2 711</td><td class="r">3 224</td></tr>
      <tr><td>Par unité (€)</td><td class="r">6,03</td><td class="r">5,20</td><td class="r">6,61</td><td class="r">5,97</td></tr>
    </table>
    <p class="note" style="margin-top:4px">La main-d'œuvre directe varie peu avec le volume : son coût unitaire baisse quand la production monte. A et B diffèrent seulement par la matière.</p>
    <p class="src">[[screen Operating/Product p.105-132]]</p>
  </div>
</div>

<div class="g64">
  <div class="card">
    <p class="ct">Les coûts qui suivent l'activité</p>
    <table class="t tight">
      <tr><th style="width:31%">Par…</th><th>Coût</th><th class="r">Valeur P-3</th><th class="r">En P1 {C}</th></tr>
      <tr><td>unité fabriquée</td><td>Energy of the manufacturing lines</td><td class="r">1,00 €</td><td class="r">1,19 €</td></tr>
      <tr><td>unité fabriquée</td><td>Subcontracted packaging</td><td class="r">0,60 €</td><td class="r">0,72 €</td></tr>
      <tr><td>unité fabriquée</td><td>Variable manufacturing costs</td><td class="r">0,20 €</td><td class="r">0,24 €</td></tr>
      <tr><td>unité vendue, TO · MR</td><td>Transport on sales</td><td class="r">0,24 · 0,10 €</td><td class="r">0,29 · 0,12 €</td></tr>
      <tr><td>machine en service</td><td>Maintenance, si contrat signé</td><td class="r">9 000 €</td><td class="r">10 730 €</td></tr>
      <tr><td>vendeur ou cadre commercial</td><td>Travelling + mission, par trimestre</td><td class="r">6 000 €</td><td class="r">7 153 €</td></tr>
      <tr><td>ventes TTC du trimestre précédent</td><td>Créances irrécouvrables (Bad debts)</td><td class="r">1 %</td><td class="r">1 %</td></tr>
      <tr><td>masse salariale</td><td>Charges sociales · provision congés payés</td><td class="r">45 % · 8,25 %</td><td class="r">inchangé</td></tr>
    </table>
    <p class="src">[[§6.1.1.1 p.57-58 ; §3.4.3.2 p.34 ; §2.1.4 p.20 ; §6.1.1.5.1 p.60 ; §4.3.1 p.41 ; §6.1.1.3.3 p.59]]. Base TTC des créances irrécouvrables vérifiée sur P-2, P-1 et P0 {C}.</p>
    <div class="fx">coût en Q &nbsp;&nbsp;&nbsp;= valeur P-3 × indice des prix de fin Q−1 / 100<br>salaire en Q = valeur P-3 × Wage index de Q / 100</div>
    <p class="note">{C} Vérifié sur P0 : maintenance 17 machines × 9 000 € × 1,1248 = 172 K€ ; salaire ouvrier 919,05 € × 1,1572 = 1 063 €. Les deux valeurs sont celles des écrans. Pour P1, l'indice de fin P0 est 119,22.</p>
  </div>
  <div class="card">
    <p class="ct">Prix, salaires, taux : tout monte <small>indices</small></p>
    <div class="lgd" style="margin-bottom:1px"><span><i class="l1"></i>Price General Index</span><span><i class="l2"></i>Wage index of the company</span></div>
    @@INFLATION@@
    <table class="t tight">
      <tr><th></th><th class="r">P-3</th><th class="r">P-2</th><th class="r">P-1</th><th class="r">P0</th></tr>
      <tr><td>Hausse des prix</td><td class="r">+3,0 %</td><td class="r">+4,0 %</td><td class="r">+5,0 %</td><td class="r"><b>+6,0 %</b></td></tr>
      <tr><td>Hausse des salaires</td><td class="r"></td><td class="r">+3,0 %</td><td class="r">+5,0 %</td><td class="r"><b>+7,0 %</b></td></tr>
      <tr><td>Taux long terme</td><td class="r">18 %</td><td class="r">19 %</td><td class="r">21 %</td><td class="r"><b>22 %</b></td></tr>
      <tr><td>Taux court terme</td><td class="r">17 %</td><td class="r">19 %</td><td class="r">22 %</td><td class="r"><b>24 %</b></td></tr>
      <tr><td>Prix de A en TO</td><td class="r">17,90</td><td class="r">18,00</td><td class="r">19,60</td><td class="r"><b>20,60</b></td></tr>
    </table>
    <p class="note" style="margin-top:3px">{C} Hausses = indice de la période / indice précédent. De P-3 à P0, le prix de A a pris 15,1 % et l'indice des prix 15,7 %.</p>
    <p class="src">[[screen General Infos p.106-133 ; memos p.87-90 ; p.98]]</p>
  </div>
</div>

<div class="g2">
  <div class="card calc">
    <p class="ct">Salaires de P1 : la hausse est déjà en route {C}</p>
    <p>Sans décision, les salaires suivent l'indice des prix de fin de période précédente. La décision 95 s'y ajoute [[§4.2.1 p.40]].</p>
    <p>Vérifié : P-1, 4 % + 1 % décidé = 5 %. P0, 5 % + 2 % décidés = 7 %. Pour P1 : 6 % + décision 95.</p>
  </div>
  <div class="card tint">
    <p class="ct">Point mort d'un couple produit-canal</p>
    <div class="fx">point mort (U) = coûts fixes / contribution unitaire<br>contribution = prix net de remises − coût variable unitaire</div>
    <p class="note">Coût variable : fabrication ou achat, plus les coûts commerciaux et administratifs variables s'il y en a [[§6.5.6 p.72]].</p>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 7
P_PROD = r"""
<div class="card tint">
  <p class="ct">De la production demandée à la production réelle</p>
  <div class="flow">
    <div class="fb"><b>Production demandée</b>Décisions 13, 24, 33, 44 en KU. A et B passent sur M1.</div><div class="fa">→</div>
    <div class="fb"><b>Machines en service</b>Décision 89 pour M1, 90 pour M2. Toutes tournent le trimestre.</div><div class="fa">→</div>
    <div class="fb"><b>Capacité théorique TC</b>Somme des capacités des machines en service.</div><div class="fa">→</div>
    <div class="fb"><b>Capacité réelle RC</b>TC × (1 − absentéisme). Entre RC et TC, des heures sup. compensent les absences.</div><div class="fa">→</div>
    <div class="fb out"><b>Au-delà de TC</b>Heures sup. programmées d'office. Plafond : 1,3 × TC.</div>
  </div>
  <div class="flow" style="margin-top:5px">
    <div class="fb"><b>Ouvriers permanents N</b>Effectif précédent + embauches − retraites − licenciements.</div><div class="fa">→</div>
    <div class="fb"><b>Disponibles Na</b>N × (1 − congés payés) − 200 pour l'atelier M.</div><div class="fa">→</div>
    <div class="fb"><b>Besoin Nn</b>20 ouvriers par machine en service, ni plus ni moins.</div><div class="fa">→</div>
    <div class="fb alt"><b>Na &lt; Nn : saisonniers</b>Appelés d'office, payés 150 % du salaire d'un permanent.</div><div class="fa" style="width:8px"></div>
    <div class="fb alt"><b>Na &gt; Nn : chômage technique</b>Payé 50 %. Bloque les heures sup. d'un atelier dont une machine est à l'arrêt.</div>
  </div>
  <p class="src" style="margin-top:4px">[[§3.5.1 à §3.5.3 p.36 ; §3.4.2.1 p.32-33 ; §3.3.1 p.29-30 ; §4.4.1 p.41-42]]. Aucune case sur la feuille pour les saisonniers, le chômage technique ou les heures sup. : ils découlent du nombre de machines et de la production demandée.</p>
</div>

<div class="g64">
  <div class="card">
    <p class="ct">Machines M1 que les ouvriers permanents peuvent servir {C}</p>
    @@WORKERS@@
    <p class="note">Formule : [N × (1 − congés) − 200] / 20. {H} Ni embauche ni licenciement ; 20 départs en retraite au début de chaque trimestre impair ; congés du 4e trimestre à 4,5 %. Au-dessus de la barre, chaque machine en service demande 20 saisonniers.</p>
    <p class="src">[[§3.5.1 p.36 ; §3.3.2.2.2 p.31 ; §4.7 p.43 ; screen General Infos, P0, p.133]]</p>
  </div>
  <div class="card">
    <p class="ct">Le parc de machines</p>
    <ul class="b">
      <li><b>18 M1 d'origine</b> : 34 295 U par machine et par trimestre, contre 65 000 U à neuf [[§3.4.5 p.35]].</li>
      <li><b>M1 neuve</b> : 65 000 U, 270 000 € HT en valeur P-3. <b>M2 neuve</b> : 60 000 U, 160 000 €, pour C seulement [[§3.4.2.2 p.33]].</li>
      <li>{C} Une M1 neuve produit autant que 1,9 machine d'origine (65 000 / 34 295), avec 20 ouvriers.</li>
      <li><b>Atelier M</b> : 200 personnes, capacité illimitée. Sans elles, M1 et M2 ne produisent pas [[§4.1.2 p.39]].</li>
      <li><b>Maintenance</b> (décision 86) : 9 000 € par machine en service, valeur P-3. Sans contrat, toutes les machines perdent 5 % de capacité la période suivante, sans rattrapage possible [[§3.4.3.2 p.34]].</li>
    </ul>
  </div>
</div>

<div class="g3">
  <div class="card calc">
    <p class="ct">P0 recalculé {C}</p>
    <p>Na = 560 × (1 − 0,036) − 200 = 339,8. Cela sert 17 machines (340 ouvriers), le choix de P0.</p>
    <p>RC = 583 015 × 0,93 = 542 204 U pour 540 000 U produites. Overtime rate 0,0 %, saisonniers 0,0 %.</p>
    <p class="src">[[screen General Infos, P0, p.133]]</p>
  </div>
  <div class="card" style="grid-column: span 2">
    <p class="ct">Capacité en P1 selon le nombre de M1 en service {C}</p>
    <table class="t tight">
      <tr><th>M1 en service</th><th class="r">TC (U)</th><th class="r">RC (U)</th><th class="r">Maximum avec heures sup.</th><th class="r">Saisonniers à prévoir</th></tr>
      <tr><td class="k">16</td><td class="r">548 720</td><td class="r">510 310</td><td class="r">663 403</td><td class="r">0</td></tr>
      <tr><td class="k">17</td><td class="r">583 015</td><td class="r">542 204</td><td class="r">704 865</td><td class="r">19</td></tr>
      <tr><td class="k">18</td><td class="r">617 310</td><td class="r">574 098</td><td class="r">746 328</td><td class="r">39</td></tr>
    </table>
    <p class="note" style="margin-top:3px">TC = machines × 34 295. RC = TC × 0,93. Maximum = 1,3 × RC. Saisonniers = 20 × machines − 321 ouvriers disponibles (540 × 0,965 − 200). {H} Présence de 93,0 % comme en P0, aucune embauche. Repère : 560 876 U vendues en P0, 861 721 U en stock.</p>
  </div>
</div>

<div class="g2">
  <div class="card">
    <p class="ct">Acheter une machine</p>
    <ul class="b">
      <li>Commandée en Q, livrée, utilisable et <b>payée comptant en Q+1</b>. TVA récupérée en Q+2.</li>
      <li>Le manuel annonce un « high risk » de hausse de prix bien au-delà de l'indice : lire la documentation de la période avant de commander.</li>
      <li>Une machine neuve ne se revend pas. Pas d'achat d'occasion.</li>
    </ul>
    <p class="src">[[§3.4.2.2 p.33 ; §3.4.4 p.34]]</p>
  </div>
  <div class="card">
    <p class="ct">Vendre une M1 d'origine</p>
    <ul class="b">
      <li>Décision 91 : 60 000 € par machine au memo P0, encaissés comptant, sans TVA. Elle tourne encore le trimestre de la vente.</li>
      <li>{C} Valeur nette comptable 121 500 € : chaque vente enregistre une perte de 61 500 €.</li>
      <li>Un reconditionnement des M1 d'origine est annoncé comme possible, sans détail à ce jour.</li>
    </ul>
    <p class="src">[[§3.4.4 p.34-35 ; memo p.90 ; §3.4.5 p.35]]</p>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 8
_GRID = [
    ("N · 1 période", [1.224, 1.194, 1.163, 1.133, 1.102, 1.071]),
    ("N · 2 périodes", [1.194, 1.163, 1.133, 1.102, 1.071, 1.041]),
    ("N · 3 périodes", [1.163, 1.133, 1.102, 1.071, 1.041, 1.010]),
    ("N · 4 périodes", [1.133, 1.102, 1.071, 1.041, 1.010, 0.979]),
    ("S · 1 période", [1.019, 0.993, 0.968, 0.942, 0.917, 0.891]),
    ("S · 2 périodes", [0.993, 0.968, 0.942, 0.917, 0.891, 0.866]),
    ("S · 3 périodes", [0.968, 0.942, 0.917, 0.891, 0.866, 0.840]),
    ("S · 4 périodes", [0.942, 0.917, 0.891, 0.866, 0.840, 0.815]),
]
_GRID_ROWS = "".join(
    f'<tr><td class="k">{name}</td>' + "".join(heat_cell(v) for v in vals) + "</tr>"
    for name, vals in _GRID
)

P_MATIERES = (r"""
<div class="g46">
  <div class="card">
    <p class="ct">Stock de matières fin P0 et consommation <small>KU</small></p>
    <div style="--lw:112px">
""" + hb("N · stock fin P0", "4 559", 4559 / 4559 * 50, "", "3 662 K€")
    + hb("N · consommation P0", "2 520", 2520 / 4559 * 50, "o")
    + '<div style="height:5px"></div>'
    + hb("S · stock fin P0", "3 708", 3708 / 4559 * 50, "", "2 622 K€")
    + hb("S · livraison P1 signée", "2 000", 2000 / 4559 * 50, "a")
    + hb("S · consommation P0", "420", 420 / 4559 * 50, "o")
    + r"""
    </div>
    <p class="note" style="margin-top:4px">{C} N couvre 1,8 trimestre de consommation P0 (4 559 / 2 520). S en couvre 8,8 et 13,6 avec la livraison de P1. Valeur moyenne en stock : N 0,80 € et S 0,71 € par unité, contre 1,224 € et 1,019 € au tarif applicable en P1.</p>
    <p class="src">[[screen Raw Materials, P0, p.135 ; §3.2.3.2 p.29]]. Fin P0 : plus de contrat N, une dernière livraison de S en P1.</p>
  </div>
  <div class="card">
    <p class="ct">Tarif de N et de S <small>€ par unité, commande de moins de 1 000 KU sur 1 période</small></p>
    @@RM_PRICE@@
    <p class="note">Le tarif publié en fin de période s'applique aux commandes de la suivante. {C} Depuis 7 ans, le tarif de N publié en fin de 3e trimestre est le plus bas de l'année et celui de fin de 1er trimestre le plus haut. S a pris 27,5 % en quatre trimestres (0,80 à 1,02).</p>
    <p class="src">[[§1.6.2 p.15-16]]. Constat sur l'historique, pas une règle du manuel.</p>
  </div>
</div>

<div class="g64">
  <div class="card">
    <p class="ct">Tarif applicable aux commandes de P1 <small>€ par unité HT, selon la quantité par période en KU</small></p>
    <table class="t tight">
      <tr><th></th><th class="r">moins de<br>1 000</th><th class="r">1 000<br>à 1 500</th><th class="r">1 500<br>à 2 000</th><th class="r">2 000<br>à 2 500</th><th class="r">2 500<br>à 3 000</th><th class="r">plus de<br>3 000</th></tr>
""" + _GRID_ROWS + r"""
    </table>
    <p class="note" style="margin-top:4px">Chaque période de contrat en plus ou chaque tranche de quantité en plus fait gagner environ 2,5 % {C}. Le manuel ne dit pas quelle colonne s'applique à une quantité égale à une borne.</p>
    <p class="src">[[screen Raw Materials, P0, p.135]]</p>
  </div>
  <div class="card warn">
    <p class="ct">Le piège du contrat répété</p>
    <p>Saisir quatre fois de suite « 1 000 KU sur 4 périodes » livre, en KU :</p>
    @@CONTRACT@@
    <p class="note" style="color:#3a3f47">Total 16 000 KU. La quantité saisie est livrée <b>à chaque période</b> du contrat, les contrats s'additionnent, et « you cannot resell surplus raw material » [[§3.2.3.2 p.28]].</p>
  </div>
</div>

<div class="g3">
  <div class="card">
    <p class="ct">Commander <small>décisions 80 à 83</small></p>
    <ul class="b">
      <li>Quantité par période (KU) et durée de 0 à 4 périodes. Prix figé à la signature.</li>
      <li>Payé en Q+1, TVA récupérée en Q+2.</li>
      <li>Rompre un contrat : environ 0,2 € par unité restant à livrer.</li>
      <li><b>Stock insuffisant</b> : achat spot automatique, tarif le plus haut du trimestre majoré de 50 %, payé comptant.</li>
    </ul>
    <p class="src">[[§3.2.3 p.28-29]]</p>
  </div>
  <div class="card calc">
    <p class="ct">Besoin de matière {C}</p>
    <div class="fx">N = Σ prod. × unités × qualité<br>S = Σ prod. × unités × (1 − qualité)</div>
    <p>Unités par produit : A 5, B 7, C 10 [[§3.2.4 p.29]].</p>
    <p class="note">Contrôle P0 : A 420 000 × 5 = 2 100 000 de N. B 120 000 × 7 = 840 000, moitié N, moitié S. Total N 2 520 000, S 420 000, comme à l'écran.</p>
  </div>
  <div class="card">
    <p class="ct">Qualité <small>% de matière N</small></p>
    <ul class="b">
      <li>N : naturelle, bonne qualité. S : synthétique, moins chère, qualité « significantly inferior ».</li>
      <li><b>10 points d'écart au plus par période.</b> Au-delà, tout le stock du produit part chez un soldeur à l'étranger, « far below manufacturing cost ». 10 points pile : pas de liquidation.</li>
      <li>P0 : A à 100, B à 50.</li>
    </ul>
    <p class="src">[[§3.2.1 et §3.2.2 p.27-28]]</p>
  </div>
</div>

<div class="card key">
  <p class="ct">Stocks de produits finis fin P0</p>
  <div class="g2">
    <div style="--lw:118px">
""" + hb("A-TO · stock", "427 040 U", 427040 / 467154 * 60, "", "5 480 K€")
    + hb("A-TO · ventes P0", "467 154 U", 60, "o")
    + hb("B-MR · stock", "434 681 U", 434681 / 467154 * 60, "", "6 077 K€")
    + hb("B-MR · ventes P0", "93 722 U", 93722 / 467154 * 60, "o")
    + r"""
    </div>
    <div>
      <p>{C} A : 0,9 trimestre de ventes en stock (427 040 / 467 154). B : 4,6 trimestres (434 681 / 93 722).</p>
      <p>Ni coût de stockage ni obsolescence, mais « the financing of stock can be costly ». Ce stock pèse dans la notation FIN007 (page 11) et sert de base au plafond d'emprunt court terme.</p>
      <p class="src">[[screen Stocks, P0, p.133 ; §5.2.1.1 p.47 ; §6.5.2.2 p.68]]</p>
    </div>
  </div>
</div>
""")

# ---------------------------------------------------------------- page 9
P_RH = (r"""
<div class="g2">
  <div class="card">
    <p class="ct">Ce que coûte chaque solution de main-d'œuvre <small>base 100 = ouvrier permanent en poste</small></p>
    <div style="--lw:156px">
""" + hb("Permanent en poste", "100", 100 / 150 * 68)
    + hb("Heures sup., jusqu'à 10 % du temps", "120", 120 / 150 * 68)
    + hb("Heures sup., de 10 à 30 %", "130", 130 / 150 * 68)
    + hb("Saisonnier ou temps partiel", "150", 68)
    + hb("Chômage technique, sans production", "50", 50 / 150 * 68, "n")
    + hb("Grève, sans production", "50", 50 / 150 * 68, "n")
    + r"""
    </div>
    <p class="note" style="margin-top:4px">L'absentéisme réduit la production sans réduire les coûts et touche aussi les saisonniers et les heures sup. Présence en P0 : 93,0 %, grève 0,0 %.</p>
    <p class="src">[[§4.4.1.1 p.41 ; §4.4.1.2 p.41-42 ; §4.4.2 p.42 ; §4.5.1 p.42 ; §4.6 p.42 ; screen General Infos, P0, p.133]]</p>
  </div>
  <div class="card">
    <p class="ct">Salaires : ce qui est automatique, ce qui se décide</p>
    <ul class="b">
      <li><b>Automatique</b> : tous les salaires suivent l'indice des prix de fin de période précédente [[§4.2.1 p.40]].</li>
      <li><b>Décision 95</b> : un pourcentage de pouvoir d'achat en plus ou en moins, pour toutes les catégories. 1 % en P-1, 2 % en P0.</li>
      <li>{C} En P1 à décision 95 nulle : salaire ouvrier ≈ 1 063 € × 1,06 = 1 127 € par mois.</li>
      <li><b>Décision 101, social effort</b> : avantages en % de la masse salariale, cumulatifs, impossibles à réduire [[§4.3.2 p.41]].</li>
      <li>Charges sociales : 45 % de tout salaire, prime et commission [[§4.3.1 p.41]].</li>
      <li>Les salariés connaissent les salaires des concurrents. Un écart net expose à une baisse de productivité ou à des grèves [[§4.2.1 p.40]].</li>
    </ul>
    <p class="note" style="margin-top:3px">Le memo de P0 annonce que l'indexation automatique « will henceforth be banned » [[p.90]]. Aucun changement de règle n'est confirmé pour le jeu.</p>
  </div>
</div>

<div class="card">
  <p class="ct">Embaucher, licencier, déplacer</p>
  <table class="t">
    <tr><th style="width:15%"></th><th style="width:40%">Ouvriers · décision 94 (positif = embauche)</th><th>Vendeurs · décisions 71 (TO) et 75 (MR)</th></tr>
    <tr><td class="k">Effectif fin P0</td><td>560, salaire moyen 1 063 € par mois</td><td>35 en TO à 1 971 €, 12 en MR à 2 621 €</td></tr>
    <tr><td class="k">Embauche</td><td>Au travail dès le début de la période. 400 € de frais, valeur P-3.</td><td>Automatique si 71 + 75 dépasse l'effectif. En TO seulement. 1 000 € de frais et 800 € d'indemnité de formation, valeurs P-3.</td></tr>
    <tr><td class="k">Délai</td><td>Aucun.</td><td>Mois 1 formation, mois 2 en doublure, mois 3 opérationnel. En MR seulement après un trimestre en TO.</td></tr>
    <tr><td class="k">Licenciement</td><td>Départ le premier jour, sans travailler. Indemnité : un trimestre de salaire, soumis aux charges.</td><td>Automatique si 71 + 75 est sous l'effectif. Indemnité 40 000 € par vendeur, valeur P-3.</td></tr>
    <tr><td class="k">Seuil</td><td>10 % de l'effectif par trimestre. Au-delà, grèves possibles.</td><td>10 % par période. Au-delà, baisse de productivité, grèves ou arrêt du travail.</td></tr>
    <tr><td class="k">Départs naturels</td><td>20 retraites au début de chaque trimestre impair, avec une allocation d'un trimestre de salaire.</td><td>Aucun.</td></tr>
    <tr><td class="k">Mobilité</td><td>Polyvalents entre M, M1 et M2.</td><td>Transfert TO vers MR gratuit et immédiat. Un transfert massif fait baisser un temps l'effort en TO.</td></tr>
  </table>
  <p class="src">[[§3.3.2.2 p.31 ; §2.1.3 p.19-20 ; §4.1.1 p.39 ; screens General Infos p.133 et Studies + ABC p.136]]. Le manuel écrit « you cannot replace workers who retire » alors que la décision 94 embauche : question 17 à l'animateur.</p>
</div>

<div class="g2">
  <div class="card calc">
    <p class="ct">Survey F : l'étude qui réduit les frais de structure {C}</p>
    <p>Elle baisse de 12 % la masse salariale de l'encadrement de production et de l'administration dès la période de l'étude, puis d'un point de plus à chaque période. Une seule fois dans le jeu [[§7.2.6 p.75]].</p>
    <table class="t tight">
      <tr><td>Coût si commandée en P1</td><td class="r">500 000 € × 1,1922 = 596 K€</td></tr>
      <tr><td>Masse salariale visée, niveau P0</td><td class="r">(752 000 + 292 553) × 1,1572 = 1 209 K€</td></tr>
      <tr><td>Avec 45 % de charges</td><td class="r">1 753 K€ par trimestre</td></tr>
      <tr><td>Économie de la première période</td><td class="r">12 % × 1 753 = 210 K€</td></tr>
      <tr><td>Économie cumulée de P1 à P8</td><td class="r">(12 + 13 + … + 19) % × 1 753 = 2 173 K€</td></tr>
    </table>
    <p class="note" style="margin-top:3px">{H} Salaires gardés au niveau de P0 et charges proportionnelles à la masse salariale. Payable comptant à la commande. [[§4.2.2 p.40-41]]</p>
  </div>
  <div class="col">
    <div class="card warn">
      <p class="ct">Ce qui déclenche un conflit social</p>
      <ul class="b">
        <li>Salaires en retrait de ceux des concurrents.</li>
        <li>Recours « excessive » au chômage technique.</li>
        <li>Licenciements au-delà de 10 % de l'effectif.</li>
        <li>Un mouvement social général, hors du contrôle de la firme.</li>
      </ul>
      <p class="note" style="margin-top:3px;color:#3a3f47">Une grève coûte la moitié du salaire sans production. Un conflit chez les vendeurs touche les ventes, pas la production [[§4.6 p.42 ; §3.3.2.2.3 p.31]].</p>
    </div>
    <div class="card tint grow">
      <p class="ct">Deux indicateurs sans mode d'emploi</p>
      <p><b>CSR</b> : influencé par les décisions sur les ressources humaines, l'énergie et les fournisseurs. Un score élevé « enhance the company's image ». <b>R&amp;D</b> : « particularly crucial » pour accéder à C. Aucune formule dans le manuel [[§4.8.5 et §4.8.6 p.44]].</p>
    </div>
  </div>
</div>
""")

# ---------------------------------------------------------------- page 10
P_TRESO = r"""
<div class="card">
  <p class="ct">Qui paie quand <small>Q = période de la décision</small></p>
  <table class="lag">
    <tr><th></th><th style="width:25%">Q</th><th style="width:27%">Q+1</th><th style="width:23%">Q+2</th></tr>
    <tr><td>Vente de produits <small>crédit client 90 jours</small></td><td><span class="io a">livraison</span></td><td><span class="io i">encaissement</span> du client · <span class="io o">décaissement</span> de la TVA sur ventes</td><td></td></tr>
    <tr><td>Vente avec escompte client <small>104</small> ou escompte bancaire <small>103</small></td><td><span class="io i">encaissement</span> · le coût passe en frais financiers</td><td><span class="io o">décaissement</span> de la TVA sur ventes</td><td></td></tr>
    <tr><td>Matières sous contrat <small>80 à 83</small></td><td><span class="io a">livraison</span> et utilisation</td><td><span class="io o">décaissement</span> TTC</td><td><span class="io i">encaissement</span> de la TVA</td></tr>
    <tr><td>Matières au spot <small>automatique</small></td><td><span class="io o">décaissement</span> TTC, tarif × 1,5</td><td><span class="io i">encaissement</span> de la TVA</td><td></td></tr>
    <tr><td>Machine neuve <small>92, 93</small></td><td><span class="io a">commande</span></td><td><span class="io a">livraison</span> · <span class="io o">décaissement</span> TTC</td><td><span class="io i">encaissement</span> de la TVA</td></tr>
    <tr><td>Salaires, charges, frais, études</td><td><span class="io o">décaissement</span></td><td></td><td></td></tr>
    <tr><td>Emprunt long terme <small>97, 98</small></td><td><span class="io a">demande</span></td><td><span class="io i">encaissement</span></td><td><span class="io o">décaissement</span> : 1er remboursement et 1ers intérêts</td></tr>
    <tr><td>Emprunt court terme <small>102</small></td><td><span class="io i">encaissement</span></td><td><span class="io o">décaissement</span> : capital et intérêts</td><td></td></tr>
    <tr><td>Overdraft <small>automatique</small></td><td><span class="io i">couvre le manque</span></td><td><span class="io o">décaissement</span> : capital et intérêts au double du taux</td><td></td></tr>
    <tr><td>Dividendes <small>105</small> · vente d'une M1 <small>91</small></td><td><span class="io o">décaissement</span> des dividendes · <span class="io i">encaissement</span> de la machine</td><td></td><td></td></tr>
  </table>
  <p class="src">[[Appendix 2 p.81-82 ; §5.2.1 p.47-48 ; §6.4 p.65-66]]. Seuls les produits finis, les machines neuves et les matières portent de la TVA, à 20 % du HT, soit 16,66 % du TTC.</p>
</div>

<div class="g2">
  <div class="card">
    <p class="ct">P1 : ce qui est déjà écrit dans le bilan de P0 {C} <small>K€</small></p>
    <table class="t tight">
      <tr class="sub"><td colspan="3">Encaissements acquis</td></tr>
      <tr><td>Client receivables</td><td class="r">9 550</td><td class="note">ventes P0 TTC 13 891 − comptant 4 341</td></tr>
      <tr><td>Créances irrécouvrables</td><td class="r">−139</td><td class="note">1 % × 13 891</td></tr>
      <tr><td>TVA à récupérer</td><td class="r">763</td><td class="note">4 577 payés en P0 × 16,66 %</td></tr>
      <tr><td>Financial revenues</td><td class="r">30</td><td class="note">2 % × prêt de 1 480</td></tr>
      <tr class="sub"><td colspan="3">Décaissements engagés</td></tr>
      <tr><td>Supplier debts</td><td class="r">−4 577</td><td class="note">matières livrées en P0</td></tr>
      <tr><td>VAT on sales</td><td class="r">−2 315</td><td class="note">TVA des ventes de P0</td></tr>
      <tr><td>Overdraft</td><td class="r">−702</td><td class="note">plus ≈ 84 d'intérêts (702 × 48 % / 4) {H}</td></tr>
      <tr><td>Loans repayments</td><td class="r">−350</td><td class="note">100 + 250</td></tr>
      <tr class="tot"><td>Solde avant l'activité de P1</td><td class="r">+2 260</td><td></td></tr>
      <tr><td>Repère : exploitation décaissée en P0</td><td class="r">−7 638</td><td class="note">Personnel 4 880, services et transport 1 716, administratif 980, taxes 62</td></tr>
      <tr class="tot"><td>Écart si P1 ressemblait à P0</td><td class="r neg">−5 378</td><td class="note">avant intérêts, dividendes, achats et paiements comptant de P1</td></tr>
    </table>
    <p class="src">[[screens Detail of Balance Sheet p.131, Cash situation p.131, P0]]. Contrôle de la méthode sur P0 : 9 222 − 1 % × 11 594 = 9 106, la valeur de l'écran.</p>
  </div>
  <div class="card">
    <p class="ct">L'escompte pour paiement comptant, décision 104 {C}</p>
    <div class="g2" style="gap:8px;align-items:start;grid-template-columns:11fr 9fr">
      <div><div class="note">Part des ventes TTC payée comptant</div>@@DISCOUNT@@</div>
      <table class="t tight">
        <tr><th></th><th class="r">Taux</th><th class="r">Comptant</th><th class="r">Coût</th></tr>
        <tr><td class="k">P-3</td><td class="r">3,0 %</td><td class="r">2 155</td><td class="r">65</td></tr>
        <tr><td class="k">P-2</td><td class="r">0 %</td><td class="r">0</td><td class="r">0</td></tr>
        <tr><td class="k">P-1</td><td class="r">4,5 %</td><td class="r">2 371</td><td class="r">107</td></tr>
        <tr><td class="k">P0</td><td class="r">7,5 %</td><td class="r">4 341</td><td class="r"><b>326</b></td></tr>
        <tr><td colspan="4" class="note">Comptant TTC et coût en K€. Part = comptant / (ventes HT × 1,2).</td></tr>
      </table>
    </div>
    <p style="margin-top:4px">Coût = taux × paiements comptant TTC. Avec 2,5 % du capital restant dû du prêt exceptionnel, on retrouve la ligne Financial expenses des quatre périodes : 157, 90, 194, 411 K€.</p>
    <p>7,5 % pour encaisser un trimestre plus tôt, à comparer à 6,0 % pour un emprunt court terme (24 % / 4) et 5,4 % pour l'escompte bancaire (0,9 × 24 % / 4).</p>
    <p class="note">{H} Taux trimestriel = taux annuel / 4, comme le manuel l'écrit pour le prêt exceptionnel. Cette décomposition ne laisse aucune place à des intérêts sur le prêt de 2 000 K€ à 18 % : question 20 à l'animateur. La part de clients qui accepte l'escompte peut varier avec la conjoncture [[§5.2.1.3 p.48]].</p>
    <p class="src">[[screens Cash situation et Income Statement p.102-131 ; p.99 ; §5.2.2.1.1 p.48]]</p>
  </div>
</div>

<div class="g3">
  <div class="card warn">
    <p class="ct">Baisser l'escompte a un coût de transition</p>
    <p>Les clients qui ne paient plus comptant paient un trimestre plus tard. Le trimestre du changement, il manque leur encaissement : il faut l'avoir financé autrement.</p>
  </div>
  <div class="card tint">
    <p class="ct">Trésorerie excédentaire</p>
    <p>Réserve jugée nécessaire : 400 000 €. Au-delà de 200 000 € de plus, le surplus est placé d'office pour un trimestre, à 0,8 fois le taux court terme [[§5.3.1 p.53]].</p>
  </div>
  <div class="card tint">
    <p class="ct">Résultat et trésorerie diffèrent</p>
    <p>Les charges de personnel du compte de résultat incluent la provision de congés payés : en P0, 5 104 K€ de charges pour 4 880 K€ décaissés [[§6.5.1 p.66-67]].</p>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 11
P_FIN = (r"""
<div class="g2">
  <div class="card">
    <p class="ct">Le prix de l'argent aux taux du memo P0 <small>% par an</small></p>
    <div style="--lw:150px">
""" + hb("Prêt exceptionnel en cours", "10 %", 10 / 48 * 54, "n")
    + hb("Prêt de 2 000 K€ en cours", "18 %", 18 / 48 * 54, "n")
    + hb("Escompte bancaire · 103", "21,6 %", 21.6 / 48 * 54, "", "0,9 × 24 %")
    + hb("Emprunt long terme · 97, 98", "22 %", 22 / 48 * 54, "", "× FIN007")
    + hb("Emprunt court terme · 102", "24 %", 24 / 48 * 54, "", "× FIN007")
    + hb("Escompte client à 7,5 % · 104", "≈ 30 %", 30 / 48 * 54, "", "7,5 % × 4")
    + hb("Overdraft · automatique", "48 %", 54, "", "2 × 24 %")
    + r"""
    </div>
    <p class="note" style="margin-top:4px">Les taux du memo sont annuels et valent pour les emprunts pris dans la période. L'escompte bancaire et l'overdraft ne sont pas modulés par FIN007. Placement automatique des excédents : 0,8 × 24 % = 19,2 %. {C} pour les produits de taux.</p>
    <p class="src">[[§5.2.2 p.48-50 ; §5.3.1 p.53 ; memo P0 p.90]]</p>
  </div>
  <div class="card">
    <p class="ct">Plafonds et garde-fous</p>
    <ul class="b">
      <li><b>Court terme</b> : 50 % des stocks du dernier bilan. Affiché pour P1 : 8 921 K€. {C} 50 % × 17 841.</li>
      <li><b>Long terme</b> : total des emprunts ≤ 40 % des capitaux propres du dernier bilan. Affiché : 5 253 K€ à demander en P1, reçus en P2. {C} 40 % × 25 382 − 4 900 de dette existante.</li>
      <li>8 périodes au plus, 4 emprunts au plus en sus du prêt exceptionnel, dont un déjà en cours. Remboursement par fractions égales à partir de Q+2.</li>
      <li><b>Remboursement anticipé</b> (106) : dernier emprunt seulement, pénalité de 1 % du capital restant × périodes restantes.</li>
      <li><b>Escompte bancaire</b> : au plus 50 % du chiffre d'affaires.</li>
      <li><b>Faillite</b> : si emprunt court terme + overdraft dépassent capital + réserves du dernier bilan (25 128 K€ fin P0), le découvert est résilié.</li>
    </ul>
    <p class="src">[[§5.2.2.1 p.48-49 ; §5.2.2.2 p.49-50 ; §5.4 p.55 ; screen Messages, P0, p.134]]</p>
  </div>
</div>

<div class="card key">
  <p class="ct">FIN007 : la note qui multiplie les taux d'emprunt à partir de P2</p>
  <div class="g64">
    <table class="t tight">
      <tr><th style="width:7%">Ratio</th><th style="width:36%">Définition</th><th class="c" style="width:11%">Note 1</th><th class="c" style="width:12%">Note 2</th><th class="c" style="width:11%">Note 3</th><th class="r">Fin P0</th></tr>
      <tr><td class="k">R1</td><td>Net equity / Total liabilities</td><td class="c">&gt; 50</td><td class="c">33 à 50</td><td class="c">≤ 33</td><td class="r">67,01 → <b>1</b></td></tr>
      <tr><td class="k">R2</td><td>Stock moyen de produits finis / ventes HT de la période</td><td class="c">&lt; 10</td><td class="c">10 à 50</td><td class="c">≥ 50</td><td class="r">100,38 → <b>3</b></td></tr>
      <tr><th></th><th></th><th class="c">Note 0,5</th><th class="c">Note 1</th><th class="c">Note 1,5</th><th></th></tr>
      <tr><td class="k">R3</td><td>Écart entre encaissements et prévision (décision 123)</td><td class="c">&lt; 10</td><td class="c">10 à 33</td><td class="c">≥ 33</td><td class="r">100,00 → <b>1,5</b> {h}</td></tr>
      <tr><td class="k">R4</td><td>Écart entre décaissements et prévision (décision 124)</td><td class="c">&lt; 10</td><td class="c">10 à 33</td><td class="c">≥ 33</td><td class="r">100,00 → <b>1,5</b> {h}</td></tr>
    </table>
    <div>
      <div class="note">Somme des quatre notes → coefficient appliqué aux taux</div>
      <div class="score">
        <div><b>3</b>0,75</div><div><b>4</b>0,85</div><div><b>5</b>0,95</div><div><b>6</b>1,00</div><div class="now"><b>7</b>1,05</div><div><b>8</b>1,15</div><div><b>9</b>1,25</div>
      </div>
      <p class="note">{C} 1 + 3 + 1,5 + 1,5 = 7, soit 1,05 : c'est le coefficient affiché à l'écran de P-3 à P0. R2 = (11 682 + 11 557) / 2 / 11 576 = 100,38 %.</p>
    </div>
  </div>
  <div class="g2" style="margin-top:5px">
    <p>{H} Les prédécesseurs n'ont saisi aucune prévision : un écart de 100 % donne la plus mauvaise note sur R3 et R4. Des prévisions 123 et 124 justes à 10 % près feraient passer la note de 7 à 5, soit un coefficient de 0,95. L'unité exacte de R3 et R4 n'est pas écrite dans le manuel : question 16.</p>
    <p>{C} Pour sortir R2 de la plus mauvaise tranche, le stock moyen de produits finis doit passer sous 50 % des ventes HT du trimestre : 5 788 K€ au niveau de ventes de P0, contre 11 620 K€ de stock moyen en P0. Un emprunt long terme à 22 % coûte 20,9 % à la note 5 et 23,1 % à la note 7.</p>
  </div>
  <p class="src">[[§5.2.2.3 p.50-51 ; screen Messages p.107-134 ; p.99]]. Le manuel ne dit pas quelle période fixe le coefficient d'un emprunt donné.</p>
</div>

<div class="g3">
  <div class="card">
    <p class="ct">Dividendes <small>décision 105</small></p>
    <ul class="b">
      <li>Payés dans le trimestre. Ils ne passent pas par le compte de résultat et réduisent les réserves.</li>
      <li>Plafond : « 10 % of the provisions which appear in the last balance sheet, increased or decreased by the result ». Sens de « provisions » à confirmer, question 12.</li>
      <li>Ils entrent dans la formation du cours de l'action.</li>
    </ul>
    <p class="src">[[§5.1.1.1.4 p.46-47 ; §5.1.1.1.2 p.46]]</p>
  </div>
  <div class="card">
    <p class="ct">Augmentation de capital <small>107, 108</small></p>
    <ul class="b">
      <li>20 % au plus des actions existantes, soit 150 000 actions {C}. Prix d'émission ≥ 20 € de nominal.</li>
      <li>Visa en fin de Q, émission en Q+1 : tout est souscrit, ou rien. Échec si le prix est trop haut face au cours de Q+1.</li>
      <li>Frais de 6 % de la valeur émise, dus même en cas d'échec.</li>
    </ul>
    <p class="src">[[§5.2.3 p.51-52]]</p>
  </div>
  <div class="card">
    <p class="ct">Impôt, actions des concurrents</p>
    <ul class="b">
      <li>Impôt sur les bénéfices : 34 % dès P1 (50 % avant). Acompte à chaque période bénéficiaire, régularisation en P4 et P8.</li>
      <li>Actions (131 à 135) : interdites en P1 et P2. Plafonds de 30 % du capital d'un concurrent et de 15 % par période. Pénalité jusqu'à 400 000 €, valeur P-3.</li>
      <li>OPA et début des transactions : à confirmer en jeu.</li>
    </ul>
    <p class="src">[[§6.1.1.5.3 p.61 ; §5.3.2 p.53-54]]</p>
  </div>
</div>
""")

# ---------------------------------------------------------------- page 12
_PC_ROWS = [
    ("Selling price · €/U", ["11", "21", "31", "41", "51", "61"], "20,60", "22,40"),
    ("Rebate to supermarkets · %", ["", "22", "", "42", "", "62"], "", "7,00"),
    ("Promotion · €/U sold", ["12", "23", "32", "43", "52", "63"], "0,30", "0,80"),
    ("Production · KU", ["13", "24", "33", "44", "53", "64"], "420", "120"),
    ("Quality · % of raw material N", ["14", "25", "34", "45", "54", "65"], "100", "50"),
    ("Recycled Packaging · yes / no", ["15", "26", "35", "46", "55", "66"], "NO", "NO"),
]


def _pc_table():
    rows = []
    for label, nums, a, b in _PC_ROWS:
        cells = "".join(
            f'<td class="c">{("<span class=dn>" + n + "</span>") if n else ""}</td>' for n in nums
        )
        rows.append(f'<tr><td class="k">{label}</td>{cells}<td class="r">{a}</td><td class="r">{b}</td></tr>')
    return "".join(rows)


def _dl(rows):
    return "".join(
        f'<tr><td><span class="dn">{n}</span></td><td>{lab}</td><td class="r">{v}</td></tr>' for n, lab, v in rows
    )


P_DECISIONS = (r"""
<div class="card">
  <p class="ct">Décisions par couple produit-canal <small>numéros et libellés de la feuille de décision, p.92-93</small></p>
  <table class="t tight">
    <tr><th></th><th class="c">A-TO</th><th class="c">A-MR</th><th class="c">B-TO</th><th class="c">B-MR</th><th class="c">C-TO</th><th class="c">C-MR</th><th class="r">P0 · A-TO</th><th class="r">P0 · B-MR</th></tr>
""" + _pc_table() + r"""
  </table>
  <p class="src">[[decision sheet p.92-93 ; past decisions p.98]]. Les quatre autres couples sont à 0 depuis P-3.</p>
</div>

<div><div class="g3">
  <div class="card">
    <p class="ct">Commercial et études</p>
    <table class="t tight"><tr><th>N°</th><th>Décision · unité</th><th class="r">P0</th></tr>
""" + _dl([
    ("71", "Sales representatives TO", "35"),
    ("72", "Commission TO · % of pre-tax sales", "0,50"),
    ("73", "Survey codes A to D, or NO", "ABC"),
    ("74", "Survey codes E to G, or NO", "NO"),
    ("75", "Sales representatives MR", "12"),
    ("76", "Quarterly bonus MR · € per rep", "600"),
    ("78", "Advertising TO · K€", "400"),
    ("79", "Advertising MR · K€", "0"),
]) + r"""
    </table>
    <p class="ct" style="margin-top:7px">Matières</p>
    <table class="t tight">
""" + _dl([
    ("80", "Raw material N per period · KU", "0"),
    ("81", "Duration of contract N · 0 to 4", "0"),
    ("82", "Raw material S per period · KU", "0"),
    ("83", "Duration of contract S · 0 to 4", "0"),
]) + r"""
    </table>
  </div>
  <div class="card">
    <p class="ct">Outil de production</p>
    <table class="t tight"><tr><th>N°</th><th>Décision · unité</th><th class="r">P0</th></tr>
""" + _dl([
    ("86", "Maintenance contract", "OUI"),
    ("87", "Water and Solvent Recycling Budget · K€", "0"),
    ("88", "Budget for Suitable Adjustments · K€", "0"),
    ("89", "M1 machines operational", "17"),
    ("90", "M2 machines operational", "0"),
    ("91", "Original M1 machines on sale", "0"),
    ("92", "M1 machines bought", "0"),
    ("93", "M2 machines bought", "0"),
]) + r"""
    </table>
    <p class="ct" style="margin-top:7px">Personnel, R&amp;D</p>
    <table class="t tight">
""" + _dl([
    ("94", "Blue collars hired or laid off", "0"),
    ("95", "Variation of the buying power · %", "2,00"),
    ("96", "Research and Development · K€", "0"),
    ("101", "Social effort · % of the payroll", "0"),
]) + r"""
    </table>
  </div>
  <div class="card">
    <p class="ct">Finance, prévisions, bourse</p>
    <table class="t tight"><tr><th>N°</th><th>Décision · unité</th><th class="r">P0</th></tr>
""" + _dl([
    ("97", "Long term loan · K€", "0"),
    ("98", "Duration of LT loan · 0 to 8", "0"),
    ("102", "Short term loan · K€", "0"),
    ("103", "Bills discounted by the bank · K€", "0"),
    ("104", "Discount, immediate payment · %", "7,50"),
    ("105", "Dividends · K€", "200"),
    ("106", "Early repayment, last LT loan", "NO"),
    ("107", "New shares on offer · KU", "0"),
    ("108", "Issue price · € per share", "0"),
    ("121", "Pre-tax sales planned · K€", ""),
    ("122", "Result planned · K€", ""),
    ("123", "Collections planned · K€", ""),
    ("124", "Disbursements planned · K€", ""),
    ("131+", "Shares of firm 1 to 5 · 131 to 135", "0"),
]) + r"""
    </table>
  </div>
</div>
<div class="src" style="margin-top:4px">[[decision sheet p.94-96 ; past decisions p.98-99]]. Pas de décisions 77, 84, 85, 99, 100. Les décisions 87, 88 et 96 n'ont aucune règle dans le manuel. Seules 123 et 124 entrent dans FIN007. Seules comptent les décisions réellement saisies dans l'ordinateur [[p.91]]. Unités : KU pour la production et les matières, K€ pour les budgets et les emprunts, € pour les prix.</div></div>

<div class="g2">
  <div class="card tint">
    <p class="ct">Ce que le logiciel fait seul, sans case à remplir</p>
    <ul class="b">
      <li>Saisonniers ou chômage technique, selon les machines mises en service.</li>
      <li>Heures supplémentaires, si la production demandée dépasse la capacité.</li>
      <li>Achats de matière au spot, si le stock ne suffit pas.</li>
      <li>Embauche ou licenciement de vendeurs, selon 71 + 75.</li>
      <li>Remise additionnelle aux supermarchés, selon les volumes.</li>
      <li>Overdraft si la trésorerie manque, placement si elle déborde.</li>
      <li>Liquidation du stock si la qualité bouge de plus de 10 points.</li>
      <li>Départ en retraite de 20 ouvriers aux trimestres impairs.</li>
    </ul>
    <p class="src">[[§3.3.2.1 p.30 ; §3.4.2.1 p.33 ; §3.2.3.4 p.29 ; §2.1.3.5 p.20 ; §2.2.2 p.21 ; §5.2.2.2.3 p.50 ; §5.3.1 p.53 ; §3.2.2.3 p.28]]</p>
  </div>
  <div class="card warn">
    <p class="ct">Numéros périmés imprimés dans le manuel</p>
    <table class="t tight">
      <tr><th style="width:38%">Sujet</th><th>Imprimé ailleurs</th><th class="r">Feuille</th></tr>
      <tr><td>Emprunt long terme</td><td>93 et 94 [[§5.2.2.1.2 p.49]]</td><td class="r"><b>97, 98</b></td></tr>
      <tr><td>Machines en service</td><td>86 et 87 [[§3.5.1 p.35]]</td><td class="r"><b>89, 90</b></td></tr>
      <tr><td>Achat de machines</td><td>89 et 90 [[§3.4.2.2 p.33]]</td><td class="r"><b>92, 93</b></td></tr>
      <tr><td>Matières</td><td>79 à 82 [[§3.2.3 p.28]]</td><td class="r"><b>80 à 83</b></td></tr>
      <tr><td>Augmentation de capital</td><td>101 et 102 [[§5.2.3 p.51]]</td><td class="r"><b>107, 108</b></td></tr>
      <tr><td>Actions</td><td>108 à 112 [[§5.3.2 p.53]]</td><td class="r"><b>131 à 135</b></td></tr>
      <tr><td>Prévisions de trésorerie</td><td>122 et 123 [[§5.2.2.3.3 p.50-51]]</td><td class="r"><b>123, 124</b></td></tr>
      <tr><td>Dividendes · social effort</td><td>49 · 95 [[index p.142 ; Appendix 1 p.78]]</td><td class="r"><b>105 · 101</b></td></tr>
    </table>
  </div>
</div>
""")

# ---------------------------------------------------------------- page 13
P_PIEGES = r"""
<div class="g2">
  <div class="card">
    <p class="ct">Les erreurs qui coûtent cher</p>
    <div class="chk">
      <div class="n">1</div><div class="x"><b>Répéter un contrat de matières.</b> La quantité est livrée à chaque période du contrat, les contrats s'empilent, le surplus ne se revend pas [[§3.2.3.2 p.28]].</div>
      <div class="n">2</div><div class="x"><b>Bouger la qualité de plus de 10 points.</b> Tout le stock du produit est liquidé loin sous son coût. B-MR a 6 077 K€ de stock [[§3.2.2.3 p.28]].</div>
      <div class="n">3</div><div class="x"><b>Demander un emprunt long terme trop tard.</b> Demandé en Q, reçu en Q+1. En attendant, il reste l'emprunt court terme ou l'overdraft au double du taux [[§5.2.2.1.1 p.48]].</div>
      <div class="n">4</div><div class="x"><b>Oublier le contrat de maintenance.</b> −5 % de capacité sur toutes les machines, sans retour possible [[§3.4.3.2 p.34]].</div>
      <div class="n">5</div><div class="x"><b>Mettre en service plus de machines que d'ouvriers.</b> Saisonniers à 150 %. L'inverse crée du chômage technique à 50 % et bloque les heures sup. [[§3.5.1 p.36]].</div>
      <div class="n">6</div><div class="x"><b>Tomber en rupture.</b> Produits finis : des clients perdus qui ne reviennent pas tous. Matières : spot à +50 % payé comptant [[§5.2.1.1 p.47-48]].</div>
      <div class="n">7</div><div class="x"><b>Accorder un avantage social ou salarial « pour voir ».</b> Le social effort ne se retire pas, un bonus régulier devient un dû [[§4.3.2 p.41 ; §2.1.2.3 p.19]].</div>
      <div class="n">8</div><div class="x"><b>Licencier plus de 10 % d'un coup.</b> Ouvriers ou vendeurs, le risque est la grève [[§3.3.2.2.3 p.31 ; §2.1.3.2 p.19]].</div>
      <div class="n">9</div><div class="x"><b>Fixer deux prix catalogue</b> pour un même produit en TO et en MR. Interdit, sanctions possibles [[§2.2.1 p.20]].</div>
      <div class="n">10</div><div class="x"><b>Compter sur un vendeur ou une machine dès la période.</b> Vendeur opérationnel au troisième mois, en MR le trimestre suivant. Machine livrée en Q+1.</div>
      <div class="n">11</div><div class="x"><b>Lancer un couple produit-canal sans stock ni budget.</b> Demande divisée par deux la première période [[§2.5 p.23]].</div>
      <div class="n">12</div><div class="x"><b>Laisser vides les cases 73 et 74</b>, ou commander deux fois la survey F [[§7.2.8 p.75-76 ; §7.2.6 p.75]].</div>
      <div class="n">13</div><div class="x"><b>Vendre une M1 d'origine sans compter.</b> Perte comptable de 61 500 € et capacité impossible à racheter d'occasion [[§3.4.4 p.34]].</div>
      <div class="n">14</div><div class="x"><b>Laisser filer la dette court terme.</b> Emprunt court terme + overdraft au-dessus de capital + réserves : faillite [[§5.4 p.55]].</div>
    </div>
  </div>
  <div class="col">
    <div class="card warn">
      <p class="ct">Ce que le manuel ne dit pas</p>
      <table class="t tight">
        <tr><th style="width:27%">Sujet</th><th>État</th><th style="width:25%">Quand le savoir</th></tr>
        <tr><td class="kw">Décisions 87, 88</td><td>Aucune règle, aucun coût, aucun effet décrit</td><td>Animateur</td></tr>
        <tr><td class="kw">Décision 96, R&amp;D</td><td>Budget sans règle. Seul l'indicateur R&amp;D est décrit</td><td>Animateur</td></tr>
        <tr><td class="kw">Produit C</td><td>Non fabricable. Critères « in a future notice »</td><td>Annonce en jeu</td></tr>
        <tr><td class="kw">CSR</td><td>Indicateur sans formule ni effet chiffré</td><td>Animateur</td></tr>
        <tr><td class="kw">Sous-traitance, ventes sous contrat, imports</td><td>Interdites entre concurrents en P0. Les écrans ont déjà les lignes, à 0</td><td>Conférence jeudi 17h30</td></tr>
        <tr><td class="kw">Actions, OPA</td><td>Interdites en P1 et P2. OPA interdites dans le manuel</td><td>Conférence vendredi 9h00</td></tr>
        <tr><td class="kw">Prix des machines neuves</td><td>Hausse possible bien au-delà de l'indice</td><td>Documentation de chaque période</td></tr>
        <tr><td class="kw">Reconditionnement des M1</td><td>Annoncé comme possible</td><td>Documentation trimestrielle</td></tr>
        <tr><td class="kw">Tours d'essai</td><td>Retour à P0 pour D1 ? Les tests comptent-ils ?</td><td>Animateur, aujourd'hui</td></tr>
        <tr><td class="kw">Numéro de la firme</td><td>Lequel des titres 131 à 135 est le nôtre</td><td>Plateforme</td></tr>
      </table>
      <p class="src">[[05_KNOWN_ISSUES.md sections E et F ; 06_QUESTIONS_FOR_ANIMATOR.md]]</p>
    </div>
    <div class="card">
      <p class="ct">Formulations à faire confirmer</p>
      <ul class="b">
        <li><b>Plafond des dividendes</b> : sens de « provisions », et assiette des 10 % [[§5.1.1.1.4 p.46]].</li>
        <li><b>Remise additionnelle MR</b> : seuil et paliers exacts [[§2.2.2 p.21]].</li>
        <li><b>Prévisions 121 à 124</b> : période visée, Q ou Q+1 ? Usage de 121 et 122 ?</li>
        <li><b>Qualité entre canaux</b> : l'écart de 10 points vaut-il entre A-TO et A-MR ? [[§3.2.2.2 p.27-28]]</li>
        <li><b>Retraites</b> : l'embauche peut-elle les compenser ? [[§3.3.2.2.2 p.31]]</li>
        <li><b>Indexation des salaires</b> : le memo de P0 parle d'interdiction [[p.90]].</li>
      </ul>
    </div>
    <div class="card key grow">
      <p class="ct">Où noter ce qui s'apprend en jeu</p>
      <p>Toute règle annoncée va dans <b>AI_CONTEXT/GAME_LOG/RULE_UPDATES.md</b>, avec l'heure, la source et le texte exact. Ce fichier prime sur le manuel et sur ce brief. Un fichier par tour de décision pour les résultats.</p>
    </div>
  </div>
</div>

<div class="card tint">
  <p class="ct">À chaque nouvelle période, cinq endroits à lire en premier</p>
  <div class="steps" style="grid-template-columns:repeat(5,1fr)">
    <div style="background:#fff"><b>1 · Memo</b>En début de période : taux long et court terme, prix d'occasion des M1, changements de règles [[§1.6 p.15]].</div>
    <div style="background:#fff"><b>2 · Messages</b>Plafonds d'emprunt court et long terme, ratios et coefficient FIN007, visa d'augmentation de capital [[§5.2.2.1.1 p.48]].</div>
    <div style="background:#fff"><b>3 · Competition</b>Prix, promotions et ventes de chaque firme et des imports. Studies + ABC pour les études commandées [[§7.1 p.74]].</div>
    <div style="background:#fff"><b>4 · Raw Materials</b>Stock, consommation et tarif applicable aux commandes de la période suivante [[§1.6.2 p.15]].</div>
    <div style="background:#fff"><b>5 · General Infos</b>Indices des prix et des salaires, capacité des machines, présence, heures sup., saisonniers [[§4.8 p.43]].</div>
  </div>
</div>
"""

# ---------------------------------------------------------------- page 14
P_CONTROLE = r"""
<div class="g2">
  <div class="card">
    <p class="ct">Sept contrôles avant de croire un chiffre</p>
    <div class="chk">
      <div class="n">1</div><div class="x"><b>Le numéro de décision.</b> Seulement ceux de la feuille (page 12). « Décision 93 » pour un emprunt ou « 49 » pour un dividende trahit une lecture du texte des chapitres.</div>
      <div class="n">2</div><div class="x"><b>La référence.</b> Chaque règle a un paragraphe et une page, chaque chiffre un écran. Sans référence, c'est à vérifier.</div>
      <div class="n">3</div><div class="x"><b>L'unité.</b> KU ou U, K€ ou €, % par an ou par trimestre, HT ou TTC.</div>
      <div class="n">4</div><div class="x"><b>Le calendrier.</b> L'effet tombe-t-il en Q, Q+1 ou Q+2 ? Tableau page 10.</div>
      <div class="n">5</div><div class="x"><b>Les identités.</b> Refaire à la main une des formules ci-contre sur un chiffre de l'écran.</div>
      <div class="n">6</div><div class="x"><b>Le monde réel.</b> Droit du travail, fiscalité ou comptabilité réels ne comblent pas un silence du manuel [[Introduction p.5]].</div>
      <div class="n">7</div><div class="x"><b>Fait, calcul ou hypothèse.</b> Une élasticité chiffrée, une prévision de ventes, une réaction des concurrents sont toujours des hypothèses.</div>
    </div>
  </div>
  <div class="card calc">
    <p class="ct">Identités à recalculer {C} <small>contrôlées sur les écrans de P0</small></p>
    <div class="fx">stock final = stock initial + production − ventes</div>
    <p class="note">A-TO : 474 194 + 420 000 − 467 154 = 427 040 U.</p>
    <div class="fx">matière N = Σ production × (5, 7 ou 10) × qualité</div>
    <div class="fx">ouvriers disponibles = N × (1 − congés) − 200<br>ouvriers nécessaires = 20 × machines en service</div>
    <div class="fx">capacité réelle = TC × (1 − absentéisme)<br>plafond = 1,3 × TC</div>
    <div class="fx">prix net MR = catalogue × (1 − remises)</div>
    <div class="fx">TVA = 20 % du HT = 16,66 % du TTC</div>
    <div class="fx">plafond court terme = 50 % × stocks<br>plafond long terme = 40 % × Net equity − dette LT</div>
    <div class="fx">encaissement = créances Q−1 − 1 % × ventes TTC Q−1</div>
    <div class="fx">coût indexé = valeur P-3 × indice fin Q−1 / 100</div>
  </div>
</div>

<div class="card">
  <p class="ct">Chiffres repères de fin P0 <small>pour repérer un ordre de grandeur faux</small></p>
  <div class="anch">
    <div><b>11 576 K€ · 254 K€</b><span>Sales, Profit period</span></div>
    <div><b>560 876 U</b><span>ventes : 467 154 A et 93 722 B</span></div>
    <div><b>540 000 U</b><span>production : 420 000 A et 120 000 B</span></div>
    <div><b>20,60 € · 22,40 €</b><span>prix catalogue de A et de B</span></div>
    <div><b>13,01 € · 14,28 €</b><span>coût de production de A et de B</span></div>
    <div><b>861 721 U</b><span>stock de produits finis, 11 557 K€</span></div>
    <div><b>4 559 · 3 708 KU</b><span>stock de N et de S</span></div>
    <div><b>617 310 U</b><span>capacité des 18 M1, 34 295 par machine</span></div>
    <div><b>560 · 35 · 12</b><span>ouvriers, vendeurs TO, vendeurs MR</span></div>
    <div><b>119,22 · 115,72</b><span>indice des prix, indice des salaires</span></div>
    <div><b>22 % · 24 %</b><span>taux long terme et court terme</span></div>
    <div><b>25 382 K€</b><span>Net equity, 67 % du bilan</span></div>
    <div><b>4 900 · 702 K€</b><span>Long term debt, Overdraft</span></div>
    <div><b>8 921 · 5 253 K€</b><span>capacités d'emprunt court et long terme</span></div>
    <div><b>26,76 €</b><span>Share price, 750 000 actions</span></div>
  </div>
  <p class="src">[[screens P0 p.129-136 ; p.98-99 ; memo p.90]]</p>
</div>

<div class="g2">
  <div class="card warn">
    <p class="ct">Valeurs piégées dans le manuel lui-même</p>
    <table class="t tight">
      <tr><th style="width:34%">Sujet</th><th>Valeur à écarter</th><th class="r" style="width:31%">Valeur retenue</th></tr>
      <tr><td>Résultat de P0</td><td>+175 [[Appendix 3 p.83]]</td><td class="r"><b>254</b> écran p.129</td></tr>
      <tr><td>Trésorerie fin P-1</td><td>+57 [[Appendix 3 p.83]]</td><td class="r"><b>147</b> écran p.121</td></tr>
      <tr><td>Valeur nette d'une M1</td><td>81 000 € [[Appendix 1 p.79]]</td><td class="r"><b>121 500 €</b> §3.4.4 p.34</td></tr>
      <tr><td>Prix d'occasion d'une M1, P-1</td><td>« 64 000 K€ » [[memo p.89]]</td><td class="r"><b>64 000 €</b></td></tr>
      <tr><td>Coût commercial de A, P0</td><td>2,66 € [[§6.5.2.3 p.69]]</td><td class="r"><b>2,80 €</b> écran p.132</td></tr>
      <tr><td>Vendeurs embauchés en P-3</td><td>0 [[Appendix 1 p.78]]</td><td class="r"><b>6</b> §2.1.3.1 p.19</td></tr>
    </table>
    <p class="src">[[05_KNOWN_ISSUES.md sections B, C, D]]</p>
  </div>
  <div class="card tint">
    <p class="ct">Vocabulaire : deux noms pour la même chose</p>
    <table class="t tight">
      <tr><td class="k">Style agency, Styling agency</td><td>le fournisseur de recycled packaging</td></tr>
      <tr><td class="k">Blue collars</td><td>les ouvriers permanents</td></tr>
      <tr><td class="k">GCI</td><td>l'indice des salaires de la firme</td></tr>
      <tr><td class="k">KE · TI</td><td>K€ · toutes taxes comprises</td></tr>
      <tr><td class="k">S.F.C.</td><td>capacité d'autofinancement : 789 K€ en P0</td></tr>
      <tr><td class="k">Screen 6 « Treasury »</td><td>l'écran Cash situation</td></tr>
      <tr><td class="k">Screen 11 « Messages »</td><td>plafonds d'emprunt et ratios FIN007</td></tr>
    </table>
    <p class="src">[[05_KNOWN_ISSUES.md section G ; ch6_accounting_reading_results.md]]</p>
  </div>
</div>

<div class="card key">
  <p class="ct">Avant de valider une feuille de décision</p>
  <div class="g4" style="gap:10px">
    <p><b>Produire.</b> Capacité réelle des machines en service, ouvriers disponibles, matière en stock pour chaque qualité.</p>
    <p><b>Vendre.</b> Stock + production face à la saison, prix cohérent avec la qualité et avec la période précédente.</p>
    <p><b>Payer.</b> Encaissements et décaissements de la période chiffrés, cases 123 et 124 remplies, financement choisi avant le découvert.</p>
    <p><b>Relire.</b> Unités, cases 73 et 74, durées des contrats, effet des décisions sur P+1 et P+2.</p>
  </div>
</div>
"""

PAGES = [
    {"cover": True, "html": P_COVER},
    {"title": "Le cadre du jeu", "lead": "Trois jours, deux tours d'essai, huit décisions. La note : moitié classement, moitié travail d'analyse.", "html": P_CADRE},
    {"title": "La firme en fin de P0", "lead": "254 K€ de bénéfice pour 11 576 K€ de ventes, des stocks lourds, une trésorerie à zéro.", "html": P_FIRME},
    {"title": "Produits, canaux, concurrence", "lead": "Deux couples produit-canal exploités sur six. Les imports sont présents sur les six, moins chers que la firme là où elle vend.", "html": P_MARCHES},
    {"title": "Les leviers commerciaux", "lead": "Prix, remise, promotion, publicité, qualité, emballage, vendeurs. Le manuel dit qu'ils agissent, jamais de combien.", "html": P_LEVIERS},
    {"title": "Coûts et marges", "lead": "A-TO dégage 1,60 € par unité, B-MR perd 0,16 €. Tous les coûts indexés montent de 6 % en P1.", "html": P_COUTS},
    {"title": "Production et capacité", "lead": "Trois limites à vérifier dans l'ordre : les machines, les ouvriers pour les servir, puis la matière.", "html": P_PROD},
    {"title": "Matières premières et stocks", "lead": "Beaucoup de matière S, moins de deux trimestres de N sans contrat en cours, plus de quatre trimestres de B en stock.", "html": P_MATIERES},
    {"title": "Personnel et salaires", "lead": "Les salaires montent seuls avec l'inflation. Chaque geste social supplémentaire est acquis pour de bon.", "html": P_RH},
    {"title": "Trésorerie : qui paie quand", "lead": "Les clients paient un trimestre plus tard, les salaires partent tout de suite. Le décalage se finance.", "html": P_TRESO},
    {"title": "Financement et notation", "lead": "Du moins cher au plus cher : escompte bancaire, emprunts, escompte client, découvert.", "html": P_FIN},
    {"title": "La feuille de décision", "lead": "Tous les numéros, leur unité et la valeur saisie en P0. Les numéros du texte des chapitres sont souvent faux.", "html": P_DECISIONS},
    {"title": "Pièges et zones d'ombre", "lead": "Quatorze erreurs que les règles punissent, et ce que le manuel laisse sans réponse.", "html": P_PIEGES},
    {"title": "Contrôler un chiffre ou une réponse d'IA", "lead": "Sept réflexes, les formules à refaire à la main et les repères de P0.", "html": P_CONTROLE},
]
