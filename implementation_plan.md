# Conception d'un Interpréteur et Encodeur Brainfuck

Ce projet vise à concevoir un interpréteur Brainfuck (pour décoder/exécuter du code Brainfuck et obtenir le message de sortie) et un encodeur (qui génère du code Brainfuck à partir d'une chaîne de caractères textuelle).

## Questions Ouvertes / Choix de Conception

> [!IMPORTANT]
> **1. Choix du langage de programmation**
> Par défaut, je propose d'implémenter cela en **Python** pour sa clarté et sa simplicité. Si vous préférez du **JavaScript/TypeScript**, du **C**, ou un autre langage, n'hésitez pas à me le signaler !
>
> **2. Stratégie d'encodage (Génération)**
> Pour encoder un message (ex: "Hello") en Brainfuck, il y a deux approches :
> - **Approche simple :** Mettre la cellule à la valeur ASCII de chaque caractère directement (ex: faire `+` 72 fois pour 'H', puis l'afficher, puis ajuster pour le caractère suivant). C'est très simple mais le code généré est long.
> - **Approche optimisée :** Utiliser des boucles de multiplication pour définir des valeurs de base proches des codes ASCII des caractères du message (ex: $10 \times 7 = 70$, puis ajouter 2 pour faire 72). Le code généré est beaucoup plus court.
> *Je propose d'implémenter une approche avec boucle simple ou optimisée par défaut.*

## Proposed Changes

### Interpréteur & Encodeur

---

#### [NEW] [brainfuck.py](file:///d:/hackaton/exo7/brainfuck.py)
Contiendra les deux fonctions principales :
- `run_brainfuck(code: str, input_data: str = "") -> str` : L'interpréteur (décodeur) qui exécute du code Brainfuck et retourne le texte généré par l'instruction `.`.
- `encode_to_brainfuck(message: str) -> str` : L'encodeur qui prend un message textuel et génère le code Brainfuck correspondant pour l'afficher.

#### [NEW] [test_brainfuck.py](file:///d:/hackaton/exo7/test_brainfuck.py)
Fichier de tests unitaires pour valider les fonctions avec des cas réels (ex: message "Hello World!", gestion des boucles imbriquées, gestion des dépassements de mémoire, etc.).

## Verification Plan

### Automated Tests
- Exécuter les tests unitaires via `python -m unittest test_brainfuck.py`.

### Manual Verification
- Encoder un message complexe et vérifier que l'interpréteur le décode correctement pour retrouver le message initial.
