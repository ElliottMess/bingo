# Générateur de Cartes de Bingo

Un script Python pour générer des cartes de bingo imprimables avec des phrases personnalisées. Chaque carte est générée aléatoirement.

[English](README.md) | **Français**

## Fonctionnalités

- **Phrases personnalisées** à partir d'un fichier CSV ou d'une liste Python
- **Cartes aléatoires** - chaque carte a une disposition unique
- **Tailles de grille flexibles** - 3x3, 4x4 ou 5x5
- **Plusieurs cartes par page** - 1, 2 ou 4 pour une impression efficace
- **Case gratuite optionnelle** au centre
- **Couleurs personnalisables** pour les en-têtes et les cellules
- **Sortie PDF** prête à imprimer

## Prérequis

```bash
pip install reportlab
```

## Démarrage Rapide

### Utilisation en ligne de commande

```bash
# Générer 10 cartes à partir d'un fichier CSV
python bingo_generator.py --csv phrases.csv --cards 10

# Générer 20 cartes, 2 par page
python bingo_generator.py --csv phrases.csv --cards 20 --per-page 2

# Titre et couleurs personnalisés
python bingo_generator.py --csv phrases.csv --title "FÊTE" --header-color "#E91E63"
```

### Utilisation en Python

```python
from bingo_generator import load_phrases_from_csv, create_bingo_cards

# Charger les phrases depuis un CSV
phrases = load_phrases_from_csv("phrases.csv", column="phrase")

# Générer les cartes
create_bingo_cards(
    phrases=phrases,
    num_cards=20,
    output_file="bingo_fete.pdf",
    title="BINGO",
    cards_per_page=2,
)
```

## Format CSV

Votre fichier CSV doit contenir au moins une colonne avec des phrases. Vous avez besoin d'un minimum de 24 phrases pour une grille standard 5x5 avec une case gratuite.

**Format simple (sans en-tête) :**
```csv
Première phrase
Deuxième phrase
Troisième phrase
```

**Avec en-tête :**
```csv
phrase
Première phrase
Deuxième phrase
Troisième phrase
```

**Plusieurs colonnes (spécifier laquelle utiliser) :**
```csv
phrase,categorie,difficulte
Quelqu'un dit synergie,mot à la mode,facile
Difficultés techniques,réunion,moyenne
```

## Options de Ligne de Commande

| Option | Description | Défaut |
|--------|-------------|--------|
| `--csv` | Chemin vers le fichier CSV avec les phrases | (utilise des exemples intégrés) |
| `--column` | Nom de colonne ou index (base 0) | `0` |
| `--no-header` | Le CSV n'a pas de ligne d'en-tête | `False` |
| `--cards` | Nombre de cartes à générer | `10` |
| `--output` | Nom du fichier PDF de sortie | `bingo_cards.pdf` |
| `--title` | Titre de la carte (utilisé aussi pour les en-têtes de colonnes) | `BINGO` |
| `--grid` | Taille de grille : 3, 4 ou 5 | `5` |
| `--per-page` | Cartes par page : 1, 2 ou 4 | `1` |
| `--no-free-space` | Désactiver la case gratuite au centre | `False` |
| `--header-color` | Couleur de fond de l'en-tête (hex) | `#4A90D9` |
| `--table-header` | Inclure une ligne d'en-tête avec les titres de colonnes | `False` |

## Exemples

### Bingo de Réunion
```bash
python bingo_generator.py --csv phrases_reunion.csv --title "RÉUNION" --cards 30 --per-page 2
```

### Bingo de Baby Shower
```bash
python bingo_generator.py --csv baby_shower.csv --title "BÉBÉ" --header-color "#FFB6C1" --cards 25
```

### Vocabulaire de Classe
```bash
python bingo_generator.py --csv mots_vocab.csv --column mot --title "VOCAB" --grid 4 --cards 30 --per-page 4
```

### Fête de Vacances
```bash
python bingo_generator.py --csv vacances.csv --title "JOYEUX" --header-color "#228B22" --no-free-space
```

## API Python

### `create_bingo_cards()`

```python
create_bingo_cards(
    phrases: list[str],        # Liste de phrases pour les cases
    num_cards: int = 10,       # Nombre de cartes uniques
    output_file: str = "bingo_cards.pdf",
    title: str = "BINGO",      # Titre et en-têtes de colonnes
    free_space: bool = True,   # Inclure une case gratuite au centre
    free_space_text: str = "FREE",
    grid_size: int = 5,        # 3, 4 ou 5
    cards_per_page: int = 1,   # 1, 2 ou 4
    header_color: str = "#4A90D9",
    cell_color: str = "#FFFFFF",
    header_text_color: str = "#FFFFFF",
    table_header: bool = False # Inclure une ligne d'en-tête de colonnes
)
```

### `load_phrases_from_csv()`

```python
load_phrases_from_csv(
    filepath: str,             # Chemin vers le fichier CSV
    column: str | int = 0,     # Nom de colonne ou index
    has_header: bool = True,   # Si le CSV a une ligne d'en-tête
) -> list[str]
```

## Nombre Minimum de Phrases Requises

| Taille de Grille | Avec Case Gratuite | Sans Case Gratuite |
|------------------|--------------------|--------------------|
| 3x3 | 8 | 9 |
| 4x4 | 16 | 16 |
| 5x5 | 24 | 25 |

Plus de phrases = plus de variété entre les cartes. Nous recommandons au moins 30 phrases pour de meilleurs résultats.

## Licence

Licence MIT - libre d'utiliser et de modifier pour tout usage.
