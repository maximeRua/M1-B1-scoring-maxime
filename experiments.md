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

## 🏁 Évaluation finale sur holdout (modèle balanced)


### Sortie console complète de `python src/evaluate.py --update-meta`

{
  "f1_macro": 0.6106,
  "f1_default": 0.4349,
  "roc_auc": 0.7346,
  "confusion_matrix": [
    [
      3423,
      1474
    ],
    [
      387,
      716
    ]
  ],
  "classification_report": {
    "Remboursé": {
      "precision": 0.8984251968503937,
      "recall": 0.6989993873800285,
      "f1-score": 0.7862639255771219,
      "support": 4897.0
    },
    "Défaut": {
      "precision": 0.3269406392694064,
      "recall": 0.6491387126019945,
      "f1-score": 0.4348618281202551,
      "support": 1103.0
    },
    "accuracy": 0.6898333333333333,
    "macro avg": {
      "precision": 0.6126829180599,
      "recall": 0.6740690499910116,
      "f1-score": 0.6105628768486885,
      "support": 6000.0
    },
    "weighted avg": {
      "precision": 0.7933672856817555,
      "recall": 0.6898333333333333,
      "f1-score": 0.7216645066613012,
      "support": 6000.0
    }
  }
}

Updated models\pyrenex_risk_v2.json with metrics_holdout.

- **Date** : 02/12/2026
- **Expérience retenue** : exp_002
- **Modèle persisté** : `models/pyrenex_risk_v2.joblib`
- **Données holdout** : `data/lending_club_holdout.csv` (sha256 4ee92fb4ac5afb5ac1e6f7f2cd878356538fa5e4f8bde9a6b5a4aaa82c8b4b12, n=6000)
- **Métriques** :
  - F1 macro : 0,6106
  - F1 défaut :0.4349
  - ROC-AUC :0.7346
  - Recall défaut : 0.6491387126019945
- **Matrice de confusion** :

|  | Pred Fully Paid | Pred Charged Off |
|---|---|---|
| **Vrai Fully Paid** | 3423 | 1474 |
| **Vrai Charged Off** | 387 | 716 |

- **Comparaison baseline 2017** : (cf. `verdict.md`)

On peut changer de modèle, même s'il n'est pas encore idéal, l'ancien ne détecté que 5% de mauvais payeurs potentiels, celui-ci monte à 65%. EN contrepartie il a 30% de fausses alertes tandis que l'ancien était à environ 1%, ce qui va nécessité plus de vérification humaine pour éviter des rejets pour rien