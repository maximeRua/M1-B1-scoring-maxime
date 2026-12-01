# Verdict — Modèle de scoring Pyrenex Crédit v2

> Document destiné à Sophie Léger (Lead Data, Pyrenex Crédit).
> 1 page max.

## Contexte

(En une phrase : pourquoi ce travail, qu'est-ce qui était attendu.)

## Démarche

(En 2-3 phrases : dataset utilisé, split, nombre de configurations testées,
critères d'évaluation.)

## Verdict chiffré — capacité de tri

| Métrique | baseline 2017 (test 2017, chiffres de son README) | v2 (holdout) | Variation |
|---|---|---|---|
| F1 macro | … | … | … |
| ROC-AUC | … | … | … |
| Rappel défaut | … | … | … |
| Précision défaut | … | … | … |

Les deux jeux diffèrent : la comparaison est indicative, dis-le dans ton
verdict. Écris « n.d. » si une métrique n'existe pas dans le README baseline.

**Configuration retenue** : (rappel des hyperparamètres principaux)

**Seuil de décision utilisé** : … — Garde ici le seuil par défaut (0,5) : tu choisiras ton seuil au challenge seuil de M1-B2.
La précision de la classe défaut se lit dans la sortie console de
`python src/evaluate.py --update-meta`, collée dans la section « holdout » de
`experiments.md`.

## Verdict chiffré — combien ça coûte (facultatif)

> Facultatif, non évalué.
> Tes hypothèses de coût, écrites noir sur blanc. Elles se dérivent du dossier
> (`loan_amnt`, `installment`, `term`), elles ne tombent pas du ciel :
>
> - un **défaut non détecté** coûte … €, parce que …
> - une **fausse alerte** coûte … €, parce que …

| Décision (holdout) | Défauts ratés (FN) | Fausses alertes (FP) | Coût total |
|---|---|---|---|
| *Plancher — tout accepter* | … | 0 | … € |
| *Plancher — tout refuser* | 0 | … | … € |
| Baseline 2017 | … | … | … € |
| **Modèle retenu (v2)** | … | … | … € |

**Mon modèle bat-il le meilleur des deux planchers ?** ☐ oui ☐ non — et si non,
qu'est-ce que j'en conclus ?

> ⚠️ Les deux planchers ne sont pas décoratifs. Un modèle qui ne les bat pas ne
> se déploie pas : il coûte des serveurs, de la maintenance et de la
> responsabilité juridique pour faire moins bien qu'une ligne de `if`.
> Si ton modèle passe dessous, regarde **ton seuil** avant de conclure que le
> modèle est mauvais.

## Trade-off explicité au métier

(2-3 phrases, en nombre de dossiers (et en euros si tu as rempli le tableau des
coûts), pas en points de F1. Qu'est-ce que le client gagne ? Qu'est-ce qu'il perd ? Combien de fausses alertes par défaut
rattrapé, et qui les instruit ?)

## Précautions avant mise en production

- Vérifier que le **schéma d'entrée** en production correspond exactement
  au schéma d'entraînement (cf. `pyrenex_risk_v2.json` → `feature_columns`)
- **Arbitrer le seuil de décision** avec l'équipe métier. Dis explicitement si
  l'arbitrage a eu lieu ou s'il reste à faire.
- Mettre en place un **monitoring** dès le déploiement (cf. M5/M6)
- Surveiller les **variables sensibles** identifiées (FICO, revenu, ancienneté
  d'emploi) — risque de disparate impact à auditer (M2/M7)

## Recommandation

✅ **Remplacer Pyrenex-risk-v1** par v2 *OU* ⛔ **Ne pas remplacer** —
choisis et justifie en une phrase, en t'appuyant sur les chiffres du tableau
ci-dessus (et sur le tableau des coûts si tu l'as rempli).

---

*Signé : <prenom> <nom>, FastIA, le YYYY-MM-DD*

---

## Seuil

> À remplir au challenge seuil de M1-B2 (tâche 8, énoncé dans le README du
> repo M1-B2) : 5 lignes. Seuil retenu et pourquoi (coût 5:1), ce qu'il coûte
> en refus, ce qu'a donné le holdout, ce que l'accuracy cache ici.

…
