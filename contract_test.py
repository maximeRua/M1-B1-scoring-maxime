"""Contract test du modèle Pyrenex-risk-v2 — à compléter.

Ce script valide que le `.joblib` packagé respecte la signature attendue
par l'API M1-B2. Plus exigeant qu'un simple `print OK` : on vérifie
shapes, classes, bornes des probas, stabilité prédictive vs notebook,
robustesse sur entrée brute et absence de fuite de données.

Seul `expected_first_proba` est à compléter. Les vérifications
`check_raw_input_robustness` et `check_no_leakage` sont fournies : lis-les,
tu dois savoir expliquer ce que chacune protège.

Mini-cours d'appui : `ressources/05_Persistance_modele_joblib_essentiel.md`
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

MODEL_PATH = Path(__file__).parent / "models" / "pyrenex_risk_v2.joblib"


def contract_test_model(
    model_path: Path,
    x_sample: pd.DataFrame,
    expected_classes: set[int] | None = None,
    expected_first_proba: list[float] | None = None,
) -> None:
    """Valide schéma + stabilité prédictive d'un modèle rechargé.

    Args:
        model_path: chemin vers le `.joblib` à valider.
        x_sample: DataFrame d'au moins 3 lignes aligné sur `feature_columns`.
        expected_classes: classes attendues (ex. ``{0, 1}``).
        expected_first_proba: probabilités attendues pour la 1re ligne,
            issues d'une référence notebook.
    """
    pipeline = joblib.load(model_path)
    prediction = pipeline.predict(x_sample.head(3))
    proba = pipeline.predict_proba(x_sample.head(3))

    assert prediction.shape == (3,), f"shape predict={prediction.shape}, attendu (3,)"
    assert proba.shape == (3, 2), f"shape predict_proba={proba.shape}, attendu (3, 2)"
    assert (proba >= 0).all() and (proba <= 1).all(), "probabilités hors [0, 1]"

    if expected_classes is not None:
        observed = set(prediction.tolist())
        assert observed <= expected_classes, (
            f"classes inattendues : {observed - expected_classes}"
        )

    if expected_first_proba is not None:
        observed = proba[0].round(6).tolist()
        reference = [round(p, 6) for p in expected_first_proba]
        assert observed == reference, (
            f"dérive prédictive — observé {observed}, référence notebook {reference}"
        )

    print("Contract test OK — shapes valides, probas dans [0,1], stabilité confirmée.")


def check_raw_input_robustness(
    model_path: Path, meta: dict, x_raw: pd.DataFrame
) -> None:
    """Le modèle rechargé prédit sur des lignes brutes « sales » sans lever d'erreur.

    On simule ce que la production enverra un jour : une modalité jamais vue
    à l'entraînement dans chaque colonne catégorielle, une valeur manquante
    dans chaque colonne numérique, et des colonnes dans le désordre.

    Args:
        model_path: chemin vers le `.joblib` à valider.
        meta: contenu du `.json` de métadonnées (clé `feature_columns`).
        x_raw: lignes brutes du holdout, sans la cible.
    """
    pipeline = joblib.load(model_path)
    numeric = meta["feature_columns"]["numeric"]
    categorical = meta["feature_columns"]["categorical"]

    dirty = x_raw.head(3).copy()
    for col in categorical:
        dirty[col] = "__modalite_inconnue__"
    for col in numeric:
        dirty[col] = float("nan")
    dirty = dirty[list(reversed(dirty.columns))]

    proba = pipeline.predict_proba(dirty)
    assert proba.shape == (3, 2), f"shape predict_proba={proba.shape}, attendu (3, 2)"
    assert (proba >= 0).all() and (proba <= 1).all(), "probabilités hors [0, 1]"
    print(
        "Robustesse OK — modalités inconnues, valeurs manquantes et colonnes "
        "dans le désordre acceptées."
    )


def check_no_leakage(model_path: Path, meta: dict, train_csv: Path) -> None:
    """Le prétraitement a été appris sur le train interne seul (80 %), pas plus.

    On refait le split du brief, puis on compare les moyennes apprises par le
    `StandardScaler` du Pipeline à celles calculées sur trois jeux : le train
    interne (attendu), le fichier d'entraînement complet (fuite du test
    interne) et train + holdout (fuite du holdout).

    Args:
        model_path: chemin vers le `.joblib` à valider.
        meta: contenu du `.json` de métadonnées (`feature_columns`, `target`).
        train_csv: `data/lending_club_train.csv`.
    """
    target_col = meta["target"]["column"]
    numeric = meta["feature_columns"]["numeric"]
    categorical = meta["feature_columns"]["categorical"]
    assert target_col not in numeric + categorical, (
        f"fuite de cible : `{target_col}` est dans les features"
    )

    pipeline = joblib.load(model_path)
    try:
        num_steps = (
            pipeline.named_steps["preprocess"].named_transformers_["num"].named_steps
        )
        learned_mean = num_steps["scaler"].mean_
    except (AttributeError, KeyError) as exc:
        raise AssertionError(
            "Pipeline inattendu : il faut les étapes `preprocess` (ColumnTransformer "
            "avec `num` → `imputer`, `scaler`) et `classifier`, comme dans src/train.py"
        ) from exc

    def scaled_mean(frame: pd.DataFrame) -> np.ndarray:
        values = frame[numeric]
        return values.fillna(values.median()).mean().to_numpy()

    df = pd.read_csv(train_csv)
    y = df[target_col].map(meta["target"]["mapping"])
    x_train, _, _, _ = train_test_split(
        df.drop(columns=[target_col]), y, test_size=0.2, stratify=y, random_state=42
    )
    holdout = pd.read_csv(train_csv.with_name("lending_club_holdout.csv"))

    for label, frame in [
        ("le fichier d'entraînement complet (test interne inclus)", df),
        ("train + holdout", pd.concat([df, holdout])),
    ]:
        assert not np.allclose(learned_mean, scaled_mean(frame), rtol=1e-9, atol=0), (
            f"fuite : le scaler a été appris sur {label}"
        )
    assert np.allclose(learned_mean, scaled_mean(x_train), rtol=1e-9, atol=0), (
        "le scaler n'a pas été appris sur le train interne (80 %) : "
        "prétraitement fait hors Pipeline, ou split différent du brief"
    )
    print(
        "Anti-fuite OK — cible hors des features, prétraitement appris sur le "
        "train interne seul."
    )


if __name__ == "__main__":
    # 1. Capture la référence proba depuis ton notebook (à coller en cellule) :
    #
    #    import joblib, pandas as pd
    #    pipeline = joblib.load("../models/pyrenex_risk_v2.joblib")
    #    x_hold = pd.read_csv("../data/lending_club_holdout.csv").drop(columns=["loan_status"])
    #    print(pipeline.predict_proba(x_hold.head(3))[0].tolist())
    #
    # 2. Colle les deux floats affichés dans `expected_first_proba` ci-dessous,
    #    puis lance `python contract_test.py` depuis la racine du repo.
    #
    # ⚠️ Le `.drop(columns=["loan_status"])` est essentiel : le pipeline
    #    attend les features uniquement, pas la cible.

    expected_first_proba: list[float] | None = (
        None  # TODO — colle ici les 2 floats du print
    )

    if expected_first_proba is None:
        raise NotImplementedError(
            "Renseigne `expected_first_proba` à partir du snippet du notebook "
            "ci-dessus, puis relance ce script."
        )

    root = Path(__file__).parent
    meta = json.loads(MODEL_PATH.with_suffix(".json").read_text(encoding="utf-8"))
    x_holdout = pd.read_csv(root / "data" / "lending_club_holdout.csv").drop(
        columns=["loan_status"]
    )

    contract_test_model(
        MODEL_PATH,
        x_sample=x_holdout,
        expected_classes={0, 1},
        expected_first_proba=expected_first_proba,
    )
    check_raw_input_robustness(MODEL_PATH, meta, x_holdout)
    check_no_leakage(MODEL_PATH, meta, root / "data" / "lending_club_train.csv")
