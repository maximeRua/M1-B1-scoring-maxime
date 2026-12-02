# Verdict — Modèle de scoring Pyrenex Crédit v2

> Document destiné à Sophie Léger (Lead Data, Pyrenex Crédit).

## Contexte

Le modèle de 2017, toujours utilisé, ne repère que 5 impayés sur 100 : il fallait décider s'il doit être remplacé par un modèle entraîné sur des données récentes

## Démarche

Le modèle a appris sur 19 200 prêts, les essais ont été comparés sur 4 800 autres (découpage 80/20 gardant la même part d'impayés), puis le modèle retenu a été évalué une seule fois sur 6 000 prêts mis de côté (holdout)
Quatre réglages de RandomForest ont été testés, en plus d'un modèle « idiot » servant de niveau minimum. Critères : F1 macro et ROC-AUC, puis rappel et précision sur les impayés

## Verdict chiffré

| Métrique | baseline 2017 (test 2017) | v2 (holdout) | Variation |
|---|---|---|---|
| F1 macro | 0,50 | 0,61 | +0,11 |
| ROC-AUC | 0,730 | 0,735 | +0,005 |
| Rappel défaut | 0,05 | 0,65 | +0,60 |
| Précision défaut | 0,61 | 0,33 | −0,28 |

Les deux jeux de test diffèrent : la comparaison est indicative.

Le F1 macro passe de 0,50 à 0,61, au prix d'une précision sur les impayés qui recule de 0,61 à 0,33. Le gain vient probablement surtout du réglage `class_weight="balanced"` 

**Configuration retenue** : RandomForest, 200 arbres, profondeur 10, 10 clients minimum par conclusion, `class_weight="balanced"`.

**Seuil de décision utilisé** : 0,5 (valeur par défaut).

## Compromis pour le métier

Le modèle repère 65 impayés sur 100, contre 5 auparavant. En contrepartie, il soupçonne à tort 30 bons clients sur 100, contre moins de 1 auparavant : sur 3 dossiers signalés, 1 seul est un vrai impayé. La ROC-AUC presque inchangée montre qu'il ne classe pas beaucoup mieux les clients mais qu'il est surtout bien plus méfiant/prudent

## Précautions avant mise en production

1. Faire vérifier par une personne chaque dossier signalé, avant tout refus.
2. Surveiller le modèle dans le temps et contrôler qu'il ne désavantage pas certains groupes (revenu, logement, ancienneté d'emploi).

## Recommandation

Remplacer Pyrenex-risk-v1 par v2 : il repère 65 impayés sur 100 au lieu de 5.

---

*Signé : Maxime, FastIA, le 2026-12-02*

---

## Seuil

> À remplir au challenge seuil de M1-B2.

…
