# Bingo Card Generator

A Python script to generate printable bingo cards with custom phrases. Each card is randomly generated.

**English** | [Français](README.fr.md)

## Features

- **Custom phrases** from CSV file or Python list
- **Randomized cards** - each card has a unique arrangement
- **Flexible grid sizes** - 3x3, 4x4, or 5x5
- **Multiple cards per page** - 1, 2, or 4 for efficient printing
- **Optional free space** in the center
- **Customizable colors** for headers and cells
- **PDF output** ready for printing

## Requirements

```bash
pip install reportlab
```

## Quick Start

### Using the command line

```bash
# Generate 10 cards from a CSV file
python bingo_generator.py --csv phrases.csv --cards 10

# Generate 20 cards, 2 per page
python bingo_generator.py --csv phrases.csv --cards 20 --per-page 2

# Custom title and colors
python bingo_generator.py --csv phrases.csv --title "PARTY" --header-color "#E91E63"
```

### Using Python

```python
from bingo_generator import load_phrases_from_csv, create_bingo_cards

# Load phrases from CSV
phrases = load_phrases_from_csv("phrases.csv", column="phrase")

# Generate cards
create_bingo_cards(
    phrases=phrases,
    num_cards=20,
    output_file="party_bingo.pdf",
    title="BINGO",
    cards_per_page=2,
)
```

## CSV Format

Your CSV file should have at least one column with phrases. You need a minimum of 24 phrases for a standard 5x5 grid with a free space.

**Simple format (no header):**
```csv
First phrase
Second phrase
Third phrase
```

**With header:**
```csv
phrase
First phrase
Second phrase
Third phrase
```

**Multiple columns (specify which to use):**
```csv
phrase,category,difficulty
Someone says synergy,buzzword,easy
Technical difficulties,meeting,medium
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--csv` | Path to CSV file with phrases | (uses built-in examples) |
| `--column` | Column name or index (0-based) | `0` |
| `--no-header` | CSV has no header row | `False` |
| `--cards` | Number of cards to generate | `10` |
| `--output` | Output PDF filename | `bingo_cards.pdf` |
| `--title` | Card title (also used for column headers) | `BINGO` |
| `--grid` | Grid size: 3, 4, or 5 | `5` |
| `--per-page` | Cards per page: 1, 2, or 4 | `1` |
| `--no-free-space` | Disable the free center space | `False` |
| `--header-color` | Header background color (hex) | `#4A90D9` |
| `--table-header` | Include a header row with column titles | `False` |

## Examples

### Meeting Bingo
```bash
python bingo_generator.py --csv meeting_phrases.csv --title "MEETING" --cards 30 --per-page 2
```

### Baby Shower Bingo
```bash
python bingo_generator.py --csv baby_shower.csv --title "BABY" --header-color "#FFB6C1" --cards 25
```

### Classroom Vocabulary
```bash
python bingo_generator.py --csv vocab_words.csv --column word --title "VOCAB" --grid 4 --cards 30 --per-page 4
```

### Holiday Party
```bash
python bingo_generator.py --csv holiday.csv --title "JOLLY" --header-color "#228B22" --no-free-space
```

## Python API

### `create_bingo_cards()`

```python
create_bingo_cards(
    phrases: list[str],        # List of phrases for the squares
    num_cards: int = 10,       # Number of unique cards
    output_file: str = "bingo_cards.pdf",
    title: str = "BINGO",      # Title and column headers
    free_space: bool = True,   # Include free space in center
    free_space_text: str = "FREE",
    grid_size: int = 5,        # 3, 4, or 5
    cards_per_page: int = 1,   # 1, 2, or 4
    header_color: str = "#4A90D9",
    cell_color: str = "#FFFFFF",
    header_text_color: str = "#FFFFFF",
    table_header: bool = False # Include column header row
)
```

### `load_phrases_from_csv()`

```python
load_phrases_from_csv(
    filepath: str,             # Path to CSV file
    column: str | int = 0,     # Column name or index
    has_header: bool = True,   # Whether CSV has header row
) -> list[str]
```

## Minimum Phrases Required

| Grid Size | With Free Space | Without Free Space |
|-----------|-----------------|-------------------|
| 3x3 | 8 | 9 |
| 4x4 | 16 | 16 |
| 5x5 | 24 | 25 |

More phrases = more variety between cards. We recommend at least 30 phrases for best results.

## License

MIT License - feel free to use and modify for any purpose.
