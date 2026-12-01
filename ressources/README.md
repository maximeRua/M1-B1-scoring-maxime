# Ressources M1-B1 — Réentraîner et challenger un modèle de scoring crédit

> Brief associé : **M1-B1**.
> Mode : individuel. Durées et déroulé : voir l'énoncé Simplonline.
> Le brief lui-même est diffusé sur **Simplonline** (énoncé + liens utiles).

Ce dossier rassemble **les 5 mini-cours pédagogiques** auxquels le brief M1-B1
fait référence + les liens officiels. Le squelette de code, ce sont les
fichiers à la **racine de ce repo** que tu as créé via « Use this template ».

---

## 📚 Ordre de mobilisation

| Tâche du brief | Mini-cours associé |
|---|---|
| 1. Comprendre la baseline `pyrenex-risk-v1` | (README du repo baseline) |
| 2. EDA du nouveau dataset Lending Club | [`01_Pandas_Sklearn_split_essentiel.md`](./01_Pandas_Sklearn_split_essentiel.md) (partie EDA) |
| 3. Préparation et split stratifié | [`01_Pandas_Sklearn_split_essentiel.md`](./01_Pandas_Sklearn_split_essentiel.md) |
| 4. Entraînement + benchmark hyperparamètres | [`02_Metrics_classif_desequilibree_essentiel.md`](./02_Metrics_classif_desequilibree_essentiel.md), [`03_RandomForest_hyperparams_essentiel.md`](./03_RandomForest_hyperparams_essentiel.md), [`04_Tracage_experiments_md_essentiel.md`](./04_Tracage_experiments_md_essentiel.md) (traçage, en continu) |
| 5. Évaluation + verdict | [`02_Metrics_classif_desequilibree_essentiel.md`](./02_Metrics_classif_desequilibree_essentiel.md) |
| 6. Persistance du modèle et contract test | [`05_Persistance_modele_joblib_essentiel.md`](./05_Persistance_modele_joblib_essentiel.md) |

> 💡 **Tu n'es pas obligé·e de lire les mini-cours en amont.** Chacun est conçu
> pour être consulté **au moment où tu en as besoin**, pendant la tâche
> correspondante : va directement à la section utile.

---

## 🛠️ Ton repo de travail

Ce dossier `ressources/` est livré dans le **repo template GitHub**
[`Formation-SIMPLON-IA/ia-g2-parcours-m1-b1`](https://github.com/Formation-SIMPLON-IA/ia-g2-parcours-m1-b1).
Si tu lis ce fichier, c'est que tu as déjà cliqué sur **« Use this template »**
et cloné ton repo perso `M1-B1-scoring-<prenom>`. Pour l'installation et le
démarrage, cf. le [`README.md`](../README.md) à la racine du
repo.

> ⚠️ Le **repo baseline** est public et **séparé** :
> [`Formation-SIMPLON-IA/pyrenex-risk-v1`](https://github.com/Formation-SIMPLON-IA/pyrenex-risk-v1).
> Tu le clones en lecture seule (`git clone https://github.com/Formation-SIMPLON-IA/pyrenex-risk-v1.git`).
> Le repo perso que tu travailles est **ton** repo, où tu produiras le
> nouveau modèle `pyrenex_risk_v2`. Tous tes commits vont chez **toi**,
> pas chez Simplon — c'est ton historique que tu pourras montrer en évaluation.

---

## 🎯 Ce qu'on cherche à atteindre

À la fin de M1-B1, tu dois avoir :

- Un **notebook d'EDA + d'entraînement** propre, exécutable top-to-bottom
- **Au moins 2 jeux d'hyperparamètres** testés sur RandomForest, comparés
- Des **métriques pertinentes pour classification déséquilibrée** : F1 macro,
  ROC-AUC, matrice de confusion
- Un **`experiments.md`** qui trace tes runs (MLflow reste possible en plus, non livré)
- Un **modèle persisté** `models/pyrenex_risk_v2.joblib` + métadonnées JSON,
  **tous deux committés dans `main`** (le brief suivant recharge ce modèle)
- Un **`verdict.md`** d'1 page : doit-on remplacer la baseline ? Pourquoi ?
- Un **repo GitHub** `M1-B1-scoring-<prenom>` avec ≥ 3 commits propres
  (`feat(eda): ...`, `feat(training): ...`, `docs(verdict): ...`)

- Les **3 preuves** dans le README du repo (tableau de métriques baseline 2017 contre v2, sortie du
  contract test, taille + sha256 du modèle)

→ Compétences visées : **C5 niveaux 1 et 2** (reproduire une démarche
d'entraînement sur un nouveau dataset, puis l'adapter).

→ ⭐ **Mission étoile optionnelle** : si le tronc est solide, ajoute
soit un Gradient Boosting + SHAP, soit un SLM léger (embedding DistilBERT du
champ `purpose` ajouté à tes features). **Non évaluée.**

---

## 🔗 Liens externes

Toutes les URLs externes utilisées dans les mini-cours sont consolidées dans
[`liens_officiels.md`](./liens_officiels.md), vérifiées avant chaque envoi
de brief.

---

## 🆘 Bloqué·e ?

1. **Relire l'Exercice guidé** du mini-cours concerné (chacun a une solution
   attendue à la fin).
2. **Comparer aux performances de la baseline** : le repo `pyrenex-risk-v1`
   donne les chiffres de référence — un écart inattendu = relire ton split.
3. **Vérifier `random_state=42`** sur toutes les fonctions stochastiques
   (`train_test_split`, `RandomForestClassifier`, etc.) → reproductibilité.
4. **Demander de l'aide**, à l'oral ou par écrit dans le fil Discord du brief :
   les deux se valent. N'attends pas d'être bloqué·e 30 min sur le même point.

**Garde-fou** : si le tronc est solide, tu peux attaquer la **mission étoile**
⭐. Sinon ne la lance pas : le tronc passe en priorité absolue.
