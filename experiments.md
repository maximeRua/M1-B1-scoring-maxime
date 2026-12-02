# Expériences — M1-B1 Pyrenex Crédit (Lending Club)

> Trace tes runs au fur et à mesure. Format : un bloc par run, avec
> configuration, hyperparamètres, F1 macro et ROC-AUC sur le **test interne
> uniquement** (ce que `train.py` affiche), verdict d'une ligne (la date est
> facultative).
> Commit à chaque run final (pas à chaque essai jetable).
>
> ⚠️ **Règle d'or — comparabilité.** Aucun score holdout dans les blocs `exp_NNN` ; la section finale « holdout » de `experiments.md` est remplie une seule fois, en tâche 5. Cf. mini-cours 04.

---

## exp_001 — RF par défaut

- **Date** 01/12/2026
- **Configuration** : default
- **Hyperparamètres** : tous par défaut, `n_jobs=-1`, `random_state=42`
- **Test interne** :
  - F1 macro :0.5136869401649095
  - ROC-AUC : 0.7157316699776305
- **Verdict** : le F1 est mauvais, le ROC-AUC est tout juste passable selon moi, proche du modèle idiot

---

## exp_002 — RF balanced

- **Date** 01/12/2026
- **Configuration** : balanced
- **Hyperparamètres** : 
        "n_estimators": 200,
        "max_depth": 10,
        "min_samples_leaf": 10,
        "class_weight": "balanced",
        "random_state": 42,
        "n_jobs": -1,
- **Test interne** :
  - F1 macro :  0.6154252576730618
  - ROC-AUC : 0.7445160928449934
- **Verdict** : Meilleur que la version par défaut mais toujours pas terrible. Meilleure ROC-AUC et F1 quasi égal à exp3 (écart de 0,003), avec des arbres plus simples

---

## exp_003 — 


- **Date** 01/12/2026
- **Configuration** : exp3
- **Hyperparamètres** : 
        "n_estimators": 200,
        "max_depth": 15,
        "min_samples_leaf": 15,
        "class_weight": "balanced",
        "random_state": 42,
        "n_jobs": -1,
- **Test interne** :
  - F1 macro :  0.6185289401228404
  - ROC-AUC : 0.7425350079841884
- **Verdict** : des scores sensiblement identiques, à peine meilleur que pour balanced en ne touchant que à max_depth et min_sampte_leaf

## exp_004 -


- **Date** 01/12/2026
- **Configuration** : exp4
- **Hyperparamètres** : 
        "n_estimators": 300,
        "max_depth": 10,
        "min_samples_leaf": 10,
        "class_weight": "balanced",
        "random_state": 42,
        "n_jobs": -1,
- **Test interne** :
  - F1 macro :  0.615050319879184
  - ROC-AUC : 0.7444010210740359
- **Verdict** : des scores sensiblement identiques, perte même par rapport à 003, ce qui signifie que ce n'est pas le n_estimators ou max_depth et min_sample_leaf qui joue vraiment
---

## 🏁 Évaluation finale sur holdout (modèle retenu)

> **À remplir une seule fois**, à la tâche 5 du brief, avec la sortie de
> l'appel unique `python src/evaluate.py --update-meta`, **après** avoir
> choisi et promu ton modèle retenu parmi les `exp_NNN` ci-dessus.
> Copie toute la sortie console de cette commande dans la section « holdout » de `experiments.md` : tu ne la relanceras pas, et c'est là que se trouvent la précision de la classe défaut et le rapport de classification.

### Sortie console complète de `python src/evaluate.py --update-meta`

```text
(colle ici)
```

- **Date** : YYYY-MM-DD HH:MM
- **Expérience retenue** : exp_NNN
- **Modèle persisté** : `models/pyrenex_risk_v2.joblib`
- **Données holdout** : `data/lending_club_holdout.csv` (sha256 …, n=…)
- **Métriques** :
  - F1 macro : …
  - F1 défaut : …
  - ROC-AUC : …
  - Recall défaut : …
- **Matrice de confusion** :

|  | Pred Fully Paid | Pred Charged Off |
|---|---|---|
| **Vrai Fully Paid** | … | … |
| **Vrai Charged Off** | … | … |

- **Comparaison baseline 2017** : (cf. `verdict.md`)