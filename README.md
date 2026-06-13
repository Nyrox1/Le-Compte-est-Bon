# Le Compte est Bon

Ce projet est une adaptation interactive en Python du célèbre jeu télévisé **"Le Compte est Bon"**. Conçu sous la forme d'une calculatrice graphique (ce projet utilise la bibliothèque graphique `graphics_nsi` fournit par mon professeur de NSI), le programme met au défi l'utilisateur de combiner plusieurs nombres à l'aide d'opérations arithmétiques pour atteindre un résultat précis.

---

## 🎮 Concept et Règles du Jeu

L'objectif est de reconstituer un nombre cible affiché à l'écran en effectuant un nombre limité de calculs successifs.
* **L'Interface :** Le jeu prend l'apparence d'une véritable calculatrice graphique (600x800 pixels) avec des bords arrondis et un écran d'affichage dédié.
* **Les Commandes :** Tout se joue à la souris ! L'utilisateur clique sur les touches numériques et les opérateurs de la calculatrice.
* **Les Opérations :** Sont disponibles les quatre opérations de base : l'addition (`+`), la soustraction (`-`), la multiplication (`*`) et la division (`/`).
* **Validation :** * La touche `AC` permet de réinitialiser la calculatrice à tout moment pour recommencer.
  * La touche `=` évalue l'expression entrée. Si le résultat correspond au nombre cible attendu, un message de félicitations s'affiche !

---

## 🚀 Comment lancer le jeu ?

### Prérequis
* Avoir Python 3 installé sur votre ordinateur.
* Disposer du module `graphics_nsi.py` dans le même dossier que le script `compte_est_bon.py`.

### Exécution
Ouvrez votre console ou votre terminal dans le dossier du projet et exécutez la commande suivante :
```bash
python3 compte_est_bon.py
```
