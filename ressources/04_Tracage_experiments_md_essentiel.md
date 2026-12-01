# Traçage d'expérimentations — `experiments.md` (et MLflow en bonus) — Mini-cours

> Brief associé : M1-B1
> Lecture juste-à-temps : va à la section utile.
> Pré-requis : avoir entraîné au moins 1 modèle.

## Pourquoi cette techno ?

Sans traçage, **tu ne peux pas répondre à la question fondamentale** :
*« Pourquoi je retiens ce modèle plutôt qu'un autre ? »*. Le client
(Pyrenex Crédit) le demande explicitement dans son mail.

Tracer une expérimentation = consigner par run :

- **Quoi** : nom de la config, modèle, dataset, version
- **Comment** : hyperparamètres, transformations, seed
- **Combien** : métriques (F1, ROC-AUC, temps, taille du modèle)
- **Verdict** : retenu / écarté + raison courte

Deux options pour tracer tes runs en M1-B1 (seul `experiments.md` est livré ; MLflow est un plus non livré) :

| Outil | Quand l'utiliser ? |
|---|---|
| **`experiments.md` versionné** | Notre standard M1-B1. Markdown, lisible, diffé sur GitHub. Aucune dépendance. |
| **MLflow** | Plus puissant (UI web, registry, comparaisons). **Optionnel** en M1, deviendra utile en M5/M6. Pas de tropisme outil — ne pas l'imposer ici. ⚠️ Sans discipline (runs inutiles, doublons, UI bruitée), MLflow se transforme vite en cimetière d'expériences inexploitable. |

Le principe : **mieux vaut un `experiments.md` discipliné qu'un MLflow
non maintenu**. On en reparle en M5 quand le besoin de gouvernance
multi-équipes apparaît.

> 🔑 **Trois règles d'or du traçage** (à garder en tête tout au long du brief)
>
> 1. **Reproductibilité** — *si un run n'est pas reproductible, il ne compte pas.*
> 2. **Décision** — *un run sans verdict (retenu / écarté + pourquoi) est un log inutile.*
> 3. **Comparabilité** — *deux runs ne se comparent que sur même split, même version du dataset, même métrique de référence.* Sinon : pommes vs poires.
>
> **Règle holdout, identique dans le brief et le README** : Aucun score holdout dans les blocs `exp_NNN` ; la section finale « holdout » de `experiments.md` est remplie une seule fois, en tâche 5.
>
> **Niveau M1-B1 attendu** : 2 à 5 runs **bien documentés** suffisent. On
> juge sur la **qualité de justification**, pas sur le volume.

## Concepts clés

- **Un run** = un entraînement complet avec une config précise. Toujours
  un **nom** (`exp_001_rf_default`), une **date** (facultative), des **métriques**, une
  **décision** (retenu / écarté).
- **Reproductible** = mêmes hyperparams + split + seed → score stable à
  10⁻³ près. Sans ça, le run ne compte pas (règle d'or n°1).
- **Comparable** = deux runs partagent le **même split**, la **même version
  du dataset** (sha256 ou tag git) et la **même métrique de référence**.
  Changer le split entre runs casse la comparaison.
- **Log vs verdict** : la section *Métriques* est **factuelle** (chiffres
  bruts, vérifiables). La section *Verdict* est **interprétative**
  (décision + raison courte). Ne pas mélanger — `experiments.md` n'est
  pas un journal d'opinions, c'est une trace d'audit.
- **Versionnement** : `experiments.md` vit **dans Git** — chaque commit
  raconte une étape de la démarche. Pour le DPO et le métier, c'est une
  preuve.
- **Pas de tableau de 100 colonnes** : 6-10 champs par run. Lisible > exhaustif.

### MLflow — quand ça devient pertinent

À partir du moment où :

- Plusieurs personnes lancent des expériences sur le même projet
- On veut comparer **plus de 10 runs** côte à côte
- On veut **enregistrer les modèles** dans un registry partagé
- On veut une **UI web** pour les non-techniciens

→ Pour Pyrenex M1, c'est **prématuré**. On reverra en M5 (CI/CD + MLOps).

## Exemple minimal qui tourne

### Squelette à copier (avant de remplir avec tes vraies valeurs)

````markdown
# Expériences — M<x>-B<y> <client>

## exp_XXX — <nom court explicite>

- **Date** (facultative) : YYYY-MM-DD HH:MM
- **Configuration** : <nom de la config passée à `--config`>
- **Hyperparamètres** : <liste exhaustive et copiable>
- **Test interne** : F1 macro = ..., ROC-AUC = ... (ce que `train.py` affiche)
- **Verdict** : ✅ retenu / ⛔ écarté — <raison courte argumentée>
````

> 💡 **Les sections *Métriques* sont factuelles, la section *Verdict* est
> interprétative.** Cette séparation est essentielle : un collègue ou un
> auditeur doit pouvoir relire tes chiffres bruts sans avoir à démêler
> tes conclusions personnelles.

### Option A — `experiments.md` rempli (notre choix)

```markdown
# Expériences — M1-B1 Pyrenex Crédit (Lending Club)

> Valeurs inventées, pour illustrer le format.

## exp_001 — RF par défaut

- **Date** (facultative) : 2025-01-15 11:20
- **Configuration** : default
- **Hyperparamètres** : tous par défaut, `n_jobs=-1`, `random_state=42`
- **Test interne** :
  - F1 macro : 0.602
  - ROC-AUC : 0.703
- **Verdict** : ⛔ écarté — F1 macro et ROC-AUC plus bas que exp_002.

## exp_002 — RF balanced

> Valeurs inventées, pour illustrer le format.

- **Date** (facultative) : 2025-01-15 14:05
- **Configuration** : balanced
- **Hyperparamètres** : `n_estimators=200`, `max_depth=10`, `class_weight='balanced'`,
  `min_samples_leaf=10`, `n_jobs=-1`, `random_state=42`
- **Test interne** :
  - F1 macro : 0.706
  - ROC-AUC : 0.741
- **Verdict** : ✅ retenu — F1 macro +0.10 et ROC-AUC +0.04 vs exp_001, avec `class_weight='balanced'`.

## Évaluation finale sur holdout (modèle retenu, remplie une seule fois en tâche 5)

- Copie toute la sortie console de cette commande dans la section « holdout » de `experiments.md` : tu ne la relanceras pas, et c'est là que se trouvent la précision de la classe défaut et le rapport de classification.
```

→ Te suffit. Diff GitHub propre, lisible en 30 secondes.

### Option B — MLflow (bonus, pour les apprenants à l'aise)

```python
# example_mlflow.py — versions testées : mlflow 2.18+
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, roc_auc_score


mlflow.set_experiment("pyrenex-risk-v2")  # crée si absent

with mlflow.start_run(run_name="exp_002_rf_balanced"):
    params = {"n_estimators": 200, "max_depth": 10, "class_weight": "balanced"}
    mlflow.log_params(params)
    mlflow.log_param("random_state", 42)
    mlflow.log_param("dataset_sha256", "a3f9...")

    model = RandomForestClassifier(random_state=42, n_jobs=-1, **params)
    model.fit(X_train, y_train)

    y_proba = model.predict_proba(X_test)[:, 1]
    mlflow.log_metric("f1_macro", f1_score(y_test, model.predict(X_test), average="macro"))
    mlflow.log_metric("roc_auc", roc_auc_score(y_test, y_proba))

    mlflow.sklearn.log_model(model, artifact_path="model")
```

Puis `mlflow ui` lance la UI web sur `http://localhost:5000`.

## Exercice guidé

À partir de tes 2 runs (jeux d'hyperparamètres) en M1-B1 :

1. Ouvre `experiments.md` et **copie-colle** le template de l'exemple
   A ci-dessus. Renomme `exp_001` et `exp_002` selon **tes** configs.
2. **Remplis chaque champ avec TES vraies valeurs** (métriques exactes,
   pas approximatives).
3. Pour chaque run, rédige **un verdict d'une ligne** : retenu ou écarté +
   pourquoi. Ne mets aucun score holdout dans ces blocs.
4. Commit dans Git avec un message du type
   `docs(experiments): add exp_001 and exp_002 with verdicts`.
5. **Mission bonus** : essaie MLflow sur un 3ᵉ run. Compare la lisibilité
   en équipe : tu préfères quoi pour ton contexte (seul·e ou en équipe) ?

**Solution attendue (point 3)** : un verdict de la forme
*« retenu — meilleur F1 macro et meilleur ROC-AUC des deux runs, grâce à
`class_weight='balanced'` »*.

## Pièges fréquents

| Piège | Conséquence |
|---|---|
| Runs sans numérotation `exp_NNN` ni date (la date est facultative) | Ordre de la démarche difficile à reconstituer |
| Hyperparams listés sans valeurs (juste `n_estimators=...`) | Run non reproductible |
| Métriques arrondies à 1 décimale | Comparaisons fines impossibles |
| Pas de verdict par run | Le lecteur ne sait pas pourquoi tel modèle est retenu |
| Tableau Excel séparé | Pas dans Git, perdu à la prochaine machine |
| Oublier `sha256` du dataset | Si le dataset change, plus de référence stable |
| Tout passer en MLflow sans discipline | `mlruns/` qui explose, aucune narration retrouvable |

### Symptôme → cause probable

| Symptôme | Cause probable |
|---|---|
| Run 2 jours plus tard donne des chiffres différents | `random_state` oublié quelque part, OU dataset modifié OU env Python différent |
| `experiments.md` devient illisible (50+ runs en vrac) | Manque de sections — séparer par semaine ou par objectif |
| MLflow UI vide alors qu'on a run plusieurs fois | `mlflow.set_experiment` oublié ou pas dans le bon dossier |
| Diff Git énorme sur `experiments.md` | Tableau au lieu de sections — préférer markdown structuré |

## Pour aller plus loin

- Doc officielle : [MLflow tracking](https://mlflow.org/docs/latest/tracking.html)
  - Article : [Reproducibility in ML — Joelle Pineau](https://www.cs.mcgill.ca/~jpineau/ReproducibilityChecklist.pdf)
  - Référence : *Hidden Technical Debt in Machine Learning Systems*, Sculley et al., NeurIPS 2015 — pour comprendre pourquoi le traçage compte.
  - À venir en M5 : *Versioning de datasets avec DVC* (en bonus si nécessaire).

## Vérification (checklist apprenant)

- [ ] Mon `experiments.md` contient **au moins 2 runs** documentés
  - [ ] Chaque run a : configuration, hyperparamètres, F1 macro et ROC-AUC sur le test interne, verdict d'une ligne
  - [ ] Mes hyperparams sont copiables-collables pour reproduire le run
  - [ ] Aucun score holdout dans les blocs `exp_NNN` ; la section finale « holdout » n'est remplie qu'une fois, en tâche 5
  - [ ] J'ai commité `experiments.md` dans Git avec un message explicite
  - [ ] Je peux montrer ce fichier à un collègue qui décide en 2 minutes