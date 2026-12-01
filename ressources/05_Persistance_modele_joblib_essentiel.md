# Persistance de modèle avec joblib + métadonnées — Mini-cours

> Brief associé : M1-B1
> Lecture juste-à-temps : va à la section utile.
> Pré-requis : modèle retenu à la fin de la tâche 4 et promu à `models/pyrenex_risk_v2.joblib`.

## Pourquoi cette techno ?

Quand le client Pyrenex demande *« livrez-nous le modèle persisté »*, il
attend :

1. Un **fichier qui se recharge** sans la moindre dépendance au notebook
   d'entraînement.
2. Une **traçabilité** : quelle version ? Quelles métriques au moment du
   serrage ? Quand a-t-il été entraîné ?
3. Une **stabilité prédictive** : *à données identiques, prédictions
   identiques*. Pas de dérive silencieuse entre notebook et API.
4. Un **environnement reproductible** : un `requirements.txt` (ou `pyproject.toml`)
   qui fige les versions des libs, idéalement consommé dans un venv ou un
   container — un `.joblib` sans son environnement, c'est une clé sans serrure.

Sans ces 4 garanties, **le modèle est inutilisable en production**. C'est
exactement ce qu'on prépare ici pour le passage en M1-B2 (API conteneurisée)
puis M5 (CI/CD).

**Alternatives à connaître :**

| Format | Quand l'utiliser ? |
|---|---|
| **joblib (.joblib)** | Standard scikit-learn. Notre choix M1. **`joblib` = wrapper de `pickle` optimisé pour les objets contenant de gros arrays NumPy** — plus rapide, compression native. |
| **pickle (.pkl)** | Standard Python plus large, mais joblib est plus rapide sur les objets contenant des arrays NumPy. À éviter pour scikit-learn. |
| **ONNX** | Format universel, déployable hors-Python. Pas pour M1 (M5 envisageable). |
| **PMML** | Anciens systèmes BI. Quasi-obsolète. |
| **`mlflow.sklearn.log_model`** | Si on utilise MLflow. Inclut versionning automatique. Bonus M1. |

> 🔑 **Règle d'or de la persistance** : *un modèle sans métadonnées n'est
> pas un modèle livrable*. Le `.joblib` seul ne dit ni qui l'a entraîné, ni
> sur quelles données, ni avec quelles performances — il est techniquement
> rechargeable mais professionnellement inexploitable.

> ⚠️ **Avertissement sécurité — à retenir tout de suite** : un fichier
> `.joblib` (comme `.pkl`) est **du code Python sérialisé**. Le charger
> exécute du code sur ta machine. **Ne jamais `joblib.load` un fichier
> dont tu ne connais pas la source.** Pour Pyrenex, le seul `.joblib`
> légitime est celui que **toi** as produit dans ce repo Git, ou celui
> qu'une pipeline CI/CD authentifiée a publié. Pas de `.joblib` reçu
> en pièce jointe, pas de `.joblib` téléchargé d'un site tiers.

### Persistance vs packaging — deux gestes distincts

On confond souvent les deux. Pour le brief M1, il faut distinguer :

| Geste | Ce qu'il produit | Outil |
|---|---|---|
| **Persistance** | Sérialiser l'objet Python entraîné en un fichier rechargeable | `joblib.dump` |
| **Packaging** | Assembler le fichier sérialisé + **métadonnées** + **version** + **artefacts adjacents** (requirements, README, hash dataset) en un livrable cohérent | convention `model/` + `.json` + tag git |

La **persistance** te donne un fichier. Le **packaging** te donne quelque
chose qu'une équipe tierce peut consommer. En M1-B2, c'est le packaging
complet que l'API consomme — pas juste le `.joblib`.

## Concepts clés

- **`joblib.dump(model, path, compress=3)`** : sérialise un objet Python
  (modèle, pipeline). `compress=3` : trade-off vitesse/taille (4 → plus
  compressé, 0 → pas compressé). Toujours **compresser** pour éviter
  les artefacts > 100 Mo qui bloquent Git.
- **`joblib.load(path)`** : recharge l'objet. Doit fonctionner sur une
  machine ne disposant **que** du fichier (et des bonnes versions de libs).
- **Versions** : un modèle `.joblib` produit avec `scikit-learn==1.5.1`
  doit être rechargé avec **la même version mineure** (ou très proche).
  Sinon : warnings, voire crash.
- **Métadonnées JSON adjacentes** : convention FastIA. À côté du
  `.joblib`, un `.json` qui décrit le modèle. Pour M5, ce JSON sera lu
  par `/info` de l'API.
- **Pipeline complet** : on persiste **le `Pipeline` scikit-learn entier**
  (préprocessing + modèle), **pas juste le classifieur**. Sinon le client
  doit ré-appliquer la préparation à la main → source d'erreurs.

### Métadonnées obligatoires en M1-B1 (contrat minimum)

Pour qu'un livrable soit accepté en M1-B1, **au moins ces 5 clés
sont obligatoires** dans le `.json` adjacent :

| Clé | Type | Pourquoi obligatoire ? |
|---|---|---|
| `model_version` | string (`v2.0.0`) | Sans version, impossible de tracer ce qui tourne en prod |
| `created_at` | ISO 8601 UTC | Pour reconstituer la chronologie de production |
| `sklearn_version` | string | Versions ≠ entre dump et load → crash silencieux |
| `dataset_sha256` | string | Identifie *les données exactes* sur lesquelles le modèle a été entraîné |
| `metrics_holdout` | dict | Performance officielle annoncée au client — ne plus jamais bouger |

Le reste des champs ci-dessous est **recommandé** mais pas bloquant — à
ajouter au fil de la rigueur exigée par le contexte.

### Convention métadonnées complète (recommandée en M1, exigée en M5)

Forme réelle écrite par `src/train.py` (les valeurs ci-dessous sont des exemples ; `feature_columns` est un dictionnaire à deux sous-clés `numeric` et `categorical`, pas une liste) :

```json
{
  "model_name": "pyrenex_risk_v2",
  "model_version": "v2.0.0",
  "config_name": "balanced",
  "created_at": "2025-01-15T16:42:00+00:00",
  "sklearn_version": "1.5.1",
  "python_version": "3.11.9",
  "dataset_sha256": "a3f9b8...",
  "hyperparameters": {
    "n_estimators": 200,
    "max_depth": 10,
    "class_weight": "balanced",
    "random_state": 42
  },
  "metrics_test_internal": {"f1_macro": 0.61, "roc_auc": 0.744},
  "feature_columns": {
    "numeric": ["loan_amnt", "int_rate", "..."],
    "categorical": ["term", "grade", "..."]
  },
  "target": {"column": "loan_status", "mapping": {"Fully Paid": 0, "Charged Off": 1}},
  "metrics_holdout": {
    "f1_macro": 0.61,
    "f1_default": 0.44,
    "roc_auc": 0.737,
    "recall_default": 0.65,
    "confusion_matrix": [[0, 0], [0, 0]]
  }
}
```

Ce JSON est **le contrat entre M1 (toi) et M5 (CI/CD)**.

## Exemple minimal qui tourne

```python
# example_persist.py — versions testées : python 3.11+, scikit-learn 1.5+, joblib 1.4+
import json
import platform
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

import joblib
import sklearn


def persist_model(
    pipeline,                # scikit-learn Pipeline complet (preprocess + classifier)
    metrics: dict[str, float],      # scores du test interne, PAS du holdout
    hyperparams: dict,
    feature_columns: dict[str, list[str]],  # {"numeric": [...], "categorical": [...]}
    dataset_path: Path,
    output_dir: Path,
    model_version: str = "v2.0.0",
) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)

    model_path = output_dir / "pyrenex_risk_v2.joblib"
    meta_path = output_dir / "pyrenex_risk_v2.json"

    # 1. Sérialiser le pipeline complet
    joblib.dump(pipeline, model_path, compress=3)

    # 2. Calculer le hash du dataset (traçabilité)
    dataset_sha256 = sha256(dataset_path.read_bytes()).hexdigest()

    # 3. Métadonnées
    metadata = {
        "model_name": "pyrenex_risk_v2",
        "model_version": model_version,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "sklearn_version": sklearn.__version__,
        "python_version": platform.python_version(),
        "dataset_sha256": dataset_sha256,
        "hyperparameters": hyperparams,
        "metrics_test_internal": metrics,
        "feature_columns": feature_columns,
    }
    # `metrics_holdout` n'est PAS écrite ici : elle l'est une seule fois, par
    # `python src/evaluate.py --update-meta` (tâche 5).
    meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    return model_path, meta_path


def contract_test_model(
    model_path: Path,
    x_sample,                       # DataFrame d'au moins 3 lignes
    expected_classes: set[int] | None = None,
    expected_first_proba: list[float] | None = None,
) -> None:
    """Contract test : valide schéma + stabilité prédictive d'un modèle rechargé.

    Plus exigeant qu'un simple `print OK` — on vérifie que le modèle respecte
    la signature attendue par l'API M1-B2 :
    - shape de `predict` et `predict_proba` cohérentes
    - classes prédites dans l'ensemble attendu
    - probabilités dans [0, 1]
    - (optionnel) stabilité bit-à-bit avec une référence notebook
    """
    pipeline = joblib.load(model_path)

    prediction = pipeline.predict(x_sample.head(3))
    proba = pipeline.predict_proba(x_sample.head(3))

    assert prediction.shape == (3,), f"shape predict={prediction.shape}, attendu (3,)"
    assert proba.shape == (3, 2), f"shape predict_proba={proba.shape}, attendu (3, 2)"
    assert (proba >= 0).all() and (proba <= 1).all(), "probabilités hors [0, 1]"

    if expected_classes is not None:
        observed = set(prediction.tolist())
        assert observed <= expected_classes, f"classes inattendues : {observed - expected_classes}"

    if expected_first_proba is not None:
        observed = proba[0].round(6).tolist()
        reference = [round(p, 6) for p in expected_first_proba]
        assert observed == reference, (
            f"dérive prédictive — observé {observed}, référence notebook {reference}"
        )

    print(f"Contract test OK — shapes valides, probas dans [0,1], stabilité confirmée.")
```

→ Tu obtiens un couple `(pyrenex_risk_v2.joblib, pyrenex_risk_v2.json)`
prêt pour M1-B2, **et** une fonction de test contractuel qui détecte la
moindre dérive entre notebook et fichier persisté.

### Le double geste : `metrics_test_internal` ≠ `metrics_holdout`

> 🔑 Le json se construit **en deux temps** — pas en un. La règle d'or
> *« le holdout n'apparaît PAS dans les runs intermédiaires »* (cf.
> mini-cours 04) impose cette séparation.

Tu vas écrire **deux clés de métriques** dans le `.json`, mais elles
n'arrivent **pas en même temps** :

| Clé | Quand l'écrire ? | Source | Outil |
|---|---|---|---|
| `metrics_test_internal` | À chaque entraînement (run de comparaison) | Split interne train/test du jeu d'entraînement (découpage 80/20 du `lending_club_train.csv`, le seul utilisé) | `python src/train.py` |
| `metrics_holdout` | **Une seule fois**, à la toute fin, sur le verdict | Le `lending_club_holdout.csv` scellé, **jamais vu pendant la sélection** | `python src/evaluate.py --update-meta` |

**Pourquoi cette gymnastique ?** Si tu écris `metrics_holdout` à chaque
itération, tu fais du *cherry-picking sur le holdout* — la métrique
publiée n'est plus une estimation honnête du modèle en production.
C'est exactement ce que Pyrenex devra défendre devant son contrôleur
interne. Le holdout doit rester **scellé** jusqu'à la décision
finale.

**Workflow concret** (squelette M1-B1 fourni) :

```bash
# 1. Tâche 4 : à chaque run de comparaison (valeurs de --config : celles de CONFIGS dans src/train.py)
python src/train.py --config default    # écrit models/pyrenex_risk_v2_default.joblib + .json (metrics_test_internal)
python src/train.py --config balanced   # écrit models/pyrenex_risk_v2_balanced.joblib + .json

# 2. Fin de tâche 4 : promotion du modèle retenu (ici : balanced) vers les noms canoniques
cp models/pyrenex_risk_v2_balanced.joblib models/pyrenex_risk_v2.joblib
cp models/pyrenex_risk_v2_balanced.json models/pyrenex_risk_v2.json

# 3. Tâche 5 : UN SEUL appel, sur le modèle promu (valeurs par défaut de --model et --data)
python src/evaluate.py --update-meta    # PATCH le .json en ajoutant metrics_holdout
```

`--update-meta` **ajoute** la clé `metrics_holdout` sans toucher au reste
du json (les autres clés survivent intactes). C'est ce json enrichi qui
sera servi par `/info` en M1-B2.

> ⚠️ **À ne pas oublier** : sans `--update-meta` dans l'appel unique de la
> tâche 5, ton json final n'aura pas `metrics_holdout` et **M1-B2 cassera** au
> runtime (`KeyError` dans `/info`). Vérifie donc que la commande est bien
> lancée avec `--update-meta` avant de la lancer.

### Format de livraison final attendu

Voilà la structure standard qu'on remet au client (et qui sera consommée
telle quelle par l'API M1-B2) :

```text
models/
├── pyrenex_risk_v2.joblib        # modèle persisté (Pipeline complet, compress=3)
└── pyrenex_risk_v2.json          # métadonnées (5 clés obligatoires + recommandées,
                                  # dont metrics_holdout patché par evaluate.py)
```

Le `requirements.txt` du repo fige les versions de libs — il vit à la
racine du repo, pas dans `models/`. Tag git `v2.0.0` sur le commit qui
publie ce dossier **après** l'appel unique de la tâche 5 (`--update-meta`) (sinon tu tagges un json
incomplet). Voilà ce qui rentre dans la pipeline M5.

## Exercice guidé

À partir de ton meilleur modèle (`exp_002` ou suivant), déjà promu à la fin
de la tâche 4 :

1. **Vérifie le Pipeline persisté** par `src/train.py` (la fonction
   `persist_model` ci-dessus est un exemple indépendant du repo, pas le code de
   `train.py`) : `models/pyrenex_risk_v2.joblib` existe,
   `joblib.load` rend un `Pipeline`, et sa taille est de quelques Mo
   (`compress=3`).
2. **Lance le contract test** dans un script séparé (`contract_test.py`) —
   **pas dans ton notebook**. `contract_test_model` existe déjà dans
   `contract_test.py` (même nom de paramètre `x_sample`) : complète son appel en lui passant `expected_first_proba` capturé depuis ton notebook
   d'entraînement. Tous les `assert` doivent passer — c'est ce qui prouve
   que ton `.joblib` est **livrable**, pas juste rechargeable.
   Le script enchaîne deux vérifications fournies. `check_raw_input_robustness`
   envoie des lignes « sales » (modalité jamais vue, valeur manquante, colonnes
   dans le désordre) : c'est `handle_unknown="ignore"` et les `SimpleImputer`
   **dans** le Pipeline qui les absorbent. `check_no_leakage` compare les
   moyennes apprises par le `StandardScaler` à celles du train interne : si
   tu avais fait un `fillna` ou un `fit_transform` sur tout le dataset avant
   le split, le test interne aurait « vu » le train, et tes scores seraient
   optimistes.
3. **Ouvre le `.json`** et vérifie que toutes les clés sont remplies. Aucune
   valeur ne doit être `null` (sauf si justifié).
4. **Vérifie `metrics_holdout`**, écrite par l'appel unique de la tâche 5
   (`python src/evaluate.py --update-meta`). Ré-ouvre le
   `.json` : les **5 clés obligatoires** sont toutes là, dont
   `metrics_holdout` non vide. Si une clé manque, ton M1-B2 cassera.
5. **Commit dans Git, dans `main`**, les 2 fichiers (`.joblib` + `.json`
   post-patch), avec un message `feat(model): persist pyrenex_risk_v2 with metadata`.
   Ils font partie du livrable : le brief suivant (M1-B2) recharge ce modèle
   depuis ton repo, sans eux il ne démarre pas. Vérifie avec
   `git ls-files models/`. Relève ensuite la **taille** et le **sha256** du
   `.joblib` committé (preuve n° 3 du README) :
   `python -c "import hashlib, pathlib; p = pathlib.Path('models/pyrenex_risk_v2.joblib'); print(p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())"`
6. **Tag git** : `git tag -a v2.0.0 -m "Pyrenex risk model v2"` —
   préparation directe pour M1-B2. **Ne tagge qu'après** `--update-meta`
   (sinon tu figes un json incomplet).

**Solution attendue (point 2)** : si l'assert sur `expected_first_proba`
échoue, le coupable habituel est qu'on a persisté **le classifieur seul** au
lieu du **Pipeline complet** — vérifie que `pipeline.named_steps` contient
bien tes étapes de preprocessing. Autres causes possibles : version sklearn
différente entre dump et load, ou jeu de features réordonné silencieusement.

## Pièges fréquents

| Piège | Conséquence |
|---|---|
| Persister `RandomForestClassifier` seul (pas le Pipeline) | Le client doit réimplémenter la préparation, source d'erreurs |
| Oublier `compress=3` | Fichier 50-200 Mo, problèmes Git, lent à charger |
| Pas de métadonnées JSON | En M5, on ne sait pas quelle version est servie |
| Versions sklearn différentes train/load | Warnings, parfois crash silencieux |
| Charger un `.joblib` venant d'une source inconnue | **Risque sécurité** : pickle peut exécuter du code arbitraire. Toujours valider la source. |
| Ne pas committer le `.joblib` et le `.json` (rester en local) | Le repo rendu ne contient pas le modèle : M1-B2 ne peut pas le recharger |
| Commiter un `.joblib` > 100 Mo dans Git | Git refuse / clone lent — utiliser Git LFS, ou stocker hors Git (S3 en M5) |
| Métadonnées dans le notebook seulement | Information perdue dès qu'on quitte le notebook |
| Oublier `--update-meta` dans l'appel de la tâche 5 | `metrics_holdout` absent du json → `KeyError` au démarrage de l'API M1-B2 |
| Écrire `metrics_holdout` dès `train.py` (avant le verdict final) | Cherry-picking sur le holdout : la métrique annoncée au client est biaisée — règle d'or *comparabilité* violée |

### Symptôme → cause probable

| Symptôme | Cause probable |
|---|---|
| `joblib.load` : `KeyError: 'sklearn.ensemble...'` | Version sklearn incompatible — recréer un venv avec la même version |
| Prédiction après reload différente de la prédiction notebook | Seul le classifieur a été persisté, pas le Pipeline — re-dump le Pipeline complet |
| `UserWarning: Trying to unpickle estimator from version X.Y when using version A.B` | Versions différentes — souvent OK si mineur identique, à vérifier en M5 |
| `.joblib` > 100 Mo | Probablement `compress=0` ou `n_estimators` énorme |
| `FileNotFoundError` en chargeant le `.joblib` dans le container Docker (M1-B2) | Path relatif vs absolu — utiliser `Path(__file__).parent / "model.joblib"` |
| `KeyError: 'metrics_holdout'` au démarrage de l'API M1-B2 | `--update-meta` manquait à l'appel de la tâche 5 en M1-B1 — écris à la formatrice avant de relancer quoi que ce soit (le holdout n'est évalué qu'une fois), puis re-commit le json dans ton repo M1-B1 et re-pull en M1-B2 |

## Pour aller plus loin

- Doc officielle : [joblib — persistence](https://joblib.readthedocs.io/en/stable/persistence.html)
- Doc officielle : [scikit-learn — model persistence](https://scikit-learn.org/stable/model_persistence.html)
- Article : [Pickling pitfalls](https://docs.python.org/3/library/pickle.html#restricting-globals) — sécurité.
- À venir en M5 : *Model Registry MLflow*, **DVC** pour les modèles, signatures cryptographiques.

## Vérification (checklist apprenant)

- [ ] J'ai persisté **le Pipeline complet** (pas juste le classifieur)
- [ ] `train.py` a produit le `.json` avec `metrics_test_internal`
- [ ] J'ai lancé **une seule fois** `python src/evaluate.py --update-meta` (tâche 5), sur le modèle promu
- [ ] Mon `.json` métadonnées contient les **5 clés obligatoires** : `model_version`, `created_at`, `sklearn_version`, `dataset_sha256`, `metrics_holdout` (toutes non-nulles)
- [ ] Mon **contract test** (`contract_test.py`) passe tous les asserts dans un script séparé
- [ ] Mon `.joblib` fait quelques Mo (sinon `compress=3` à vérifier)
- [ ] Mon `requirements.txt` est figé et co-localisé avec le repo
- [ ] `git ls-files models/` liste bien le `.joblib` et le `.json` (committés dans `main`)
- [ ] J'ai commité + taggé `v2.0.0` dans Git **après** `--update-meta` — prêt à être tiré en M1-B2
