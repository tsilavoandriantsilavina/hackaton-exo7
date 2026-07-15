# Brainfuck Interpreter & Encoder

Ce projet fournit un module Python complet et optimisé pour interpréter (décoder) et encoder des messages textuels en langage **Brainfuck**.

## 📋 Table des matières
1. [Fonctionnalités](#-fonctionnalités)
2. [Structure du projet](#-structure-du-projet)
3. [Prérequis](#-prérequis)
4. [Comment lancer le projet](#-comment-lancer-le-projet)
   - [Exécution des tests unitaires](#exécution-des-tests-unitaires)
   - [Utilisation de l'interface en ligne de commande (CLI)](#utilisation-de-linterface-en-ligne-de-commande-cli)
5. [Résolution de l'Exo7](#-résolution-de-lexo7)

---

## 🚀 Fonctionnalités

- **Interpréteur robuste (`run_brainfuck`)** :
  - Gestion du ruban (mémoire de 30 000 cellules par défaut).
  - Validation du parenthésage des boucles `[` et `]` avec pré-calcul des sauts de boucle pour une exécution ultra-rapide.
  - Gestion des entrées utilisateur pour l'instruction `,`.
- **Encodeur optimisé (`encode_to_brainfuck`)** :
  - Génère du code Brainfuck à partir de n'importe quelle chaîne de caractères.
  - Utilise des boucles de multiplication intelligentes pour minimiser la taille du code généré (contrairement à une approche naïve qui ferait de simples incrémentations).
- **Interface CLI complète** : Permet de décoder des fichiers, des chaînes de caractères directes ou d'encoder du texte directement depuis le terminal.

---

## 📁 Structure du projet

- **[`brainfuck.py`](file:///d:/hackaton/exo7/brainfuck.py)** : Contient l'interpréteur, l'encodeur de messages, et la logique CLI principale.
- **[`test_brainfuck.py`](file:///d:/hackaton/exo7/test_brainfuck.py)** : Contient une suite de tests unitaires pour valider les comportements (boucles imbriquées, gestion des entrées, cas d'erreurs de syntaxe, encodage optimal).

---

## 🛠️ Prérequis

- **Python 3.10+** (aucune dépendance externe n'est requise, uniquement la bibliothèque standard Python).

---

## 💻 Comment lancer le projet

### Exécution des tests unitaires

Pour vous assurer que tout fonctionne correctement, vous pouvez lancer la suite de tests unitaires avec la commande suivante dans votre terminal :

```bash
python test_brainfuck.py
```
ou via le module `unittest` :
```bash
python -m unittest test_brainfuck.py
```

### Utilisation de l'interface en ligne de commande (CLI)

Le fichier `brainfuck.py` peut être exécuté directement depuis la console grâce à sa CLI intégrée.

#### 1. Décoder (Exécuter) du code Brainfuck

Pour exécuter directement du code Brainfuck passé en argument :
```bash
python brainfuck.py -r " ++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
```

> [!TIP]
> **Note importante :** Si le code Brainfuck commence par un tiret `-` (comme le message de l'Exo7), commencez la chaîne par un espace (`" -..."`) afin d'éviter que le terminal ou le parseur d'arguments ne le confonde avec un paramètre CLI.

#### 2. Décoder du code Brainfuck depuis un fichier

Si vous possédez un fichier contenant du code Brainfuck (ex: `script.bf`) :
```bash
python brainfuck.py -f script.bf
```

#### 3. Encoder du texte en Brainfuck

Pour générer du code Brainfuck qui affichera un message spécifique :
```bash
python brainfuck.py -e "Bonjour"
```

#### 4. Fournir une entrée pour l'instruction `,`

Si le code à exécuter requiert des entrées utilisateur, utilisez l'option `-i` ou `--input` :
```bash
python brainfuck.py -r ",>,>,.<.<." -i "XYZ"
```

---

## 🏝️ Résolution de l'Exo7

Le message secret des habitants de l'île encodé dans le Brainfuck suivant :
```brainfuck
----[---->+<]>++.[--->+<]>++.--------.[--->+<]>---.--.+++[->+++<]>++.++++++++++++++.[--->+<]>-----.-[--->++<]>+.------.+++++++.-[--->+<]>.-[---->+<]>++.[->+++<]>+.+++++++++++++.[--->+<]>-.-[---->+<]>++.[->+++<]>+.+++++++++++.+++.-------.-------.-[->+++<]>.---[----->++<]>.-------------.+++.---.+.-----.-[->+++<]>.--[->++++<]>--.[------>+<]>.+++++++++++.+[->+++<]>++.-[->+++<]>.+[----->+<]>+.[--->+<]>-.-[---->+<]>++.-[--->++<]>--.-------.++.++++++++.----------.--[--->+<]>-.-----.-.
```

Peut être résolu en lançant :
```bash
python brainfuck.py -r " ----[---->+<]>++.[--->+<]>++.--------.[--->+<]>---.--.+++[->+++<]>++.++++++++++++++.[--->+<]>-----.-[--->++<]>+.------.+++++++.-[--->+<]>.-[---->+<]>++.[->+++<]>+.+++++++++++++.[--->+<]>-.-[---->+<]>++.[->+++<]>+.+++++++++++.+++.-------.-------.-[->+++<]>.---[----->++<]>.-------------.+++.---.+.-----.-[->+++<]>.--[->++++<]>--.[------>+<]>.+++++++++++.+[->+++<]>++.-[->+++<]>.+[----->+<]>+.[--->+<]>-.-[---->+<]>++.-[--->++<]>--.-------.++.++++++++.----------.--[--->+<]>-.-----.-."
```

**Message décodé :**
> **"Ametrao kely any aloha rehefa vita ny hackaton"**
