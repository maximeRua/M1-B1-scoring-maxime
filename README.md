# M1-B1 — Squelette repo (Pyrenex Crédit scoring)

> **Repo template GitHub.** Clique sur **« Use this template »** en haut à
> droite de cette page → **Create a new repository** → nomme-le
> `M1-B1-scoring-<prenom>` sur **ton** compte GitHub personnel.
> C'est ce nouveau repo que tu clones pour travailler.
>
> **Seul `main` est corrigé.** Un travail resté sur une autre branche
> n'existe pas pour la correction. Tu rends en déposant le lien de ton repo
> sur Simplonline.

L'énoncé complet est publié sur **Simplonline** : c'est lui qui fait foi pour
les tâches, les livrables et les critères. Ce README est ton tableau de bord.
Le déroulé du jour est donné par la formatrice.

---

## 🚀 Démarrage

Python **3.11**, un environnement virtuel par repo (ne réutilise pas celui d'un autre brief).

```bash
# 0. Clone ton repo perso fraîchement créé
git clone git@github.com:<ton-user>/M1-B1-scoring-<prenom>.git
cd M1-B1-scoring-<prenom>

# 1. Environnement virtuel (Python 3.11)
python -m venv .venv && source .venv/bin/activate     # Linux/macOS
# .venv\Scripts\activate                              # Windows
#    ▸ Avec uv : uv venv --python 3.11 && source .venv/bin/activate
#      (un `uv venv` n'embarque PAS pip : utilise `uv pip install`)

# 2. Dépendances
pip install -r requirements.txt

# 3. Kernel Jupyter = ton venv (une fois par repo, venv activé)
python -m ipykernel install --user --name m1-b1 --display-name "Python (M1-B1)"
#    puis dans Jupyter / VS Code / PyCharm : choisis le kernel « Python (M1-B1) »

# 4. Vérification
python src/train.py --help     # → doit afficher l'usage du script
```

Si ces commandes marchent, ton poste est prêt. Dans le notebook, vérifie que
`import sys; print(sys.executable)` affiche un chemin dans `.venv/` : sinon,
le notebook tourne sur un autre Python que celui où tu as installé les
dépendances.

---

## 📁 Structure du repo

```
M1-B1-scoring-<prenom>/
├── data/
│   ├── lending_club_train.csv           # fourni, dans le repo
│   └── lending_club_holdout.csv         # fourni — à ne PAS toucher avant la tâche 5
├── notebooks/
│   └── M1-B1_template.ipynb             # à dupliquer en M1-B1_<prenom>_scoring.ipynb
├── src/
│   ├── preprocess.py                    # transformations reproductibles
│   ├── train.py                         # script d'entraînement
│   └── evaluate.py                      # métriques sur holdout
├── models/                              # pyrenex_risk_v2.joblib + .json : à COMMITTER (candidats intermédiaires `_<config>` : non commités)
│   └── .gitkeep
├── ressources/                          # 📚 mini-cours d'appui (lecture juste-à-temps)
├── contract_test.py                     # à compléter — contrat du .joblib + robustesse entrée brute + anti-fuite
├── experiments.md                       # à compléter run par run
├── verdict.md                           # à rédiger à la tâche 5
├── requirements.txt
├── .gitignore
└── README.md (ce fichier — à compléter avec tes 3 preuves)
```

Le **dataset est dans le repo** : rien à télécharger.

---

## 🧭 Ordre des tâches

Les durées et le détail de chaque tâche sont dans l'énoncé Simplonline.

| # | Tâche | Mini-cours |
|---|---|---|
| 1 | Cloner et comprendre la baseline [`pyrenex-risk-v1`](https://github.com/Formation-SIMPLON-IA/pyrenex-risk-v1) (lecture seule) | — |
| 2 | EDA du nouveau dataset (3 visualisations + 1 paragraphe) | [`01`](./ressources/01_Pandas_Sklearn_split_essentiel.md) |
| 3 | Dans `src/preprocess.py`, remplis les listes `NUMERIC_FEATURES` et `CATEGORICAL_FEATURES` : le reste du prétraitement est fourni. Split stratifié, `random_state=42`. Le holdout reste intact. | [`01`](./ressources/01_Pandas_Sklearn_split_essentiel.md) |
| 4 | Baseline triviale (`DummyClassifier`), puis au moins 2 jeux d'hyperparamètres (`python src/train.py --config <nom>`), tracés dans `experiments.md`. Fin de tâche 4 : promotion du modèle retenu (`cp models/pyrenex_risk_v2_<config>.joblib models/pyrenex_risk_v2.joblib`, idem pour le `.json`). Aucun score holdout dans les blocs `exp_NNN` ; la section finale « holdout » de `experiments.md` est remplie une seule fois, en tâche 5. | [`02`](./ressources/02_Metrics_classif_desequilibree_essentiel.md), [`03`](./ressources/03_RandomForest_hyperparams_essentiel.md), [`04`](./ressources/04_Tracage_experiments_md_essentiel.md) |
| 5 | Un seul appel : `python src/evaluate.py --update-meta` (évaluation sur le holdout, une seule fois). Copie toute la sortie console de cette commande dans la section « holdout » de `experiments.md` : tu ne la relanceras pas, et c'est là que se trouvent la précision de la classe défaut et le rapport de classification. Puis `verdict.md`. Garde ici le seuil par défaut (0,5) : tu choisiras ton seuil au challenge seuil de M1-B2, sur le test interne, jamais sur le holdout. | [`02`](./ressources/02_Metrics_classif_desequilibree_essentiel.md) |
| 6 | Commit du `.joblib` + `.json` **dans `main`**, contract test, README, tag `v2.0.0` | [`05`](./ressources/05_Persistance_modele_joblib_essentiel.md) |

Ordre de mobilisation détaillé : [`ressources/README.md`](./ressources/README.md).

---

## 🧾 Les 3 preuves à coller ici (à la place d'une démo)

Colle-les dans cette section de ton README, une fois ton modèle final committé.
Tu les obtiens sans travail supplémentaire.

1. **Tableau de métriques** : baseline 2017 (test 2017, chiffres de son README) contre ton modèle v2 (holdout), le même que dans `verdict.md`. Les deux jeux diffèrent : la comparaison est indicative. « n.d. » si une métrique n'est pas dans le README baseline.
2. **Sortie complète de `python contract_test.py`** : les 3 lignes « Contract test OK », « Robustesse OK », « Anti-fuite OK ». Dessous, une phrase par vérification : que protège `check_raw_input_robustness` ? que protège `check_no_leakage` ?
3. **Taille et sha256 du modèle committé** :
   ```bash
   python -c "import hashlib, pathlib; p = pathlib.Path('models/pyrenex_risk_v2.joblib'); print(p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())"
   ```

---

## ✅ Checklist de rendu

- [ ] Tout est dans `main` (seul `main` est corrigé)
- [ ] `models/pyrenex_risk_v2.joblib` et `models/pyrenex_risk_v2.json` sont committés (`git ls-files models/`)
- [ ] `python contract_test.py` passe en entier (contrat, robustesse, anti-fuite)
- [ ] `experiments.md` : au moins 2 runs ; aucun score holdout dans les blocs `exp_NNN`, section finale « holdout » remplie une seule fois
- [ ] `verdict.md` : 1 page max, recommandation tranchée, seuil nommé
- [ ] Les 3 preuves sont collées dans ce README, avec les commandes pour reproduire l'entraînement (3 lignes max : environnement virtuel, `pip install -r requirements.txt`, `python src/train.py --config <config retenue>` ; cette dernière régénère le fichier candidat, le modèle livré est sa copie promue par `cp`)
- [ ] Au moins 3 commits `type(scope): description`, tag `v2.0.0` poussé (`git push --tags`)
- [ ] Lien du repo déposé sur Simplonline

---

## ✏️ Conventions de code

- Python 3.11
- Type hints sur toutes les signatures publiques
- Pas de `print` dans les fonctions de `src/` (l'affichage de `main()` en ligne de commande est toléré)
- `random_state=42` partout où il y a de l'aléa
- `pathlib.Path` pour les chemins (pas de `os.path`)

---

## 🆘 Bloqué·e ?

1. Relis le mini-cours correspondant à ta tâche (cf.
   [`./ressources/README.md`](./ressources/README.md)).
2. `ModuleNotFoundError` ou mauvaise version d'une lib **dans le notebook**
   alors que `pip list` est bon dans le terminal → le kernel n'est pas celui
   du venv : refais l'étape 3 du Démarrage et change de kernel.
3. Vérifie ton split avec **2 runs successifs** : mêmes shapes, mêmes
   contenus → reproductibilité OK.
4. Compare tes métriques à celles de la baseline `pyrenex-risk-v1` :
   un écart énorme = relis ton preprocessing.
5. Demande de l'aide, **à l'oral ou par écrit** dans le fil Discord du brief :
   les deux se valent. Par écrit, colle la commande lancée et le message
   d'erreur complet.
