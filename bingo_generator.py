#!/usr/bin/env python3
"""
Bingo Card Generator
Generates printable bingo cards with custom phrases.
Each card has randomized placement of phrases.
"""

import random

from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen import canvas


def create_bingo_cards(
    phrases: list[str],
    num_cards: int = 10,
    output_file: str = "bingo_cards.pdf",
    title: str = "BINGO",
    free_space: bool = True,
    free_space_text: str = "FREE",
    grid_size: int = 5,
    cards_per_page: int = 1,
    header_color: str = "#4A90D9",
    cell_color: str = "#FFFFFF",
    header_text_color: str = "#FFFFFF",
    table_header: bool = False
):
    """
    Generate bingo cards as a PDF.

    Args:
        phrases: List of phrases/words for the bingo squares
        num_cards: Number of unique cards to generate
        output_file: Output PDF filename
        title: Title shown at top (also used for column headers if 5x5)
        free_space: Whether to include a free space in center
        free_space_text: Text for the free space
        grid_size: Size of grid (3, 4, or 5)
        cards_per_page: Number of cards per page (1, 2, or 4)
        header_color: Hex color for header row
        cell_color: Hex color for cells
        header_text_color: Hex color for header text
        table_header: Whether to include a header row with column titles
    """

    # Validate inputs
    squares_needed = grid_size * grid_size
    if free_space and grid_size % 2 == 1:
        squares_needed -= 1  # One less needed for free space

    if len(phrases) < squares_needed:
        raise ValueError(
            f"Need at least {squares_needed} phrases for a {grid_size}x{grid_size} grid. "
            f"Got {len(phrases)}."
        )

    # Set up page
    page_width, page_height = letter
    c = canvas.Canvas(output_file, pagesize=letter)

    # Calculate card dimensions based on cards per page
    margin = 0.5 * inch

    if cards_per_page == 1:
        card_width = page_width - 2 * margin
        card_height = page_height - 2 * margin - 0.5 * inch  # Room for title
        cards_layout = [(margin, margin + 0.5 * inch)]
    elif cards_per_page == 2:
        card_width = page_width - 2 * margin
        card_height = (page_height - 3 * margin) / 2 - 0.3 * inch
        cards_layout = [
            (margin, page_height / 2 + margin / 2),
            (margin, margin),
        ]
    else:  # 4 cards per page
        card_width = (page_width - 3 * margin) / 2
        card_height = (page_height - 3 * margin) / 2 - 0.3 * inch
        cards_layout = [
            (margin, page_height / 2 + margin / 2),
            (page_width / 2 + margin / 2, page_height / 2 + margin / 2),
            (margin, margin),
            (page_width / 2 + margin / 2, margin),
        ]

    # Calculate cell size
    cell_width = card_width / grid_size
    cell_height = (card_height - 0.4 * inch) / \
        (grid_size + 1)  # +1 for header row

    # Colors
    header_bg = HexColor(header_color)
    cell_bg = HexColor(cell_color)
    header_txt = HexColor(header_text_color)

    # Generate column headers
    if grid_size == 5 and len(title) >= 5:
        headers = list(title[:5].upper())
    else:
        headers = [str(i + 1) for i in range(grid_size)]

    # Generate cards
    card_count = 0
    page_card_index = 0

    for card_num in range(num_cards):
        # Get position for this card
        x_offset, y_offset = cards_layout[page_card_index]

        # Draw card title
        c.setFont("Helvetica-Bold", 14 if cards_per_page > 1 else 18)
        c.setFillColor(black)
        title_y = y_offset + card_height + 0.15 * inch
        c.drawCentredString(x_offset + card_width / 2,
                            title_y, f"{title} - Card #{card_num + 1}")

        if table_header == True:

            # Draw header row
            c.setFillColor(header_bg)
            header_y = y_offset + card_height - cell_height
            for col in range(grid_size):
                cell_x = x_offset + col * cell_width
                c.rect(cell_x, header_y, cell_width,
                       cell_height, fill=1, stroke=1)

            # Draw header text
            c.setFillColor(header_txt)
            font_size = min(24, cell_width /
                            2) if cards_per_page == 1 else min(16, cell_width / 2)
            c.setFont("Helvetica-Bold", font_size)
            for col, header in enumerate(headers):
                cell_x = x_offset + col * cell_width
                text_x = cell_x + cell_width / 2
                text_y = header_y + cell_height / 2 - font_size / 3
                c.drawCentredString(text_x, text_y, header)

        # Randomly select phrases for this card
        selected = random.sample(phrases, squares_needed)

        # Draw grid cells
        phrase_index = 0
        center = grid_size // 2

        for row in range(grid_size):
            for col in range(grid_size):
                cell_x = x_offset + col * cell_width
                cell_y = y_offset + card_height - (row + 2) * cell_height

                # Draw cell background
                c.setFillColor(cell_bg)
                c.rect(cell_x, cell_y, cell_width,
                       cell_height, fill=1, stroke=1)

                # Determine cell content
                is_center = (row == center and col ==
                             center and grid_size % 2 == 1)
                if free_space and is_center:
                    text = free_space_text
                    c.setFillColor(header_bg)
                    c.rect(cell_x, cell_y, cell_width,
                           cell_height, fill=1, stroke=1)
                    c.setFillColor(header_txt)
                else:
                    text = selected[phrase_index]
                    phrase_index += 1
                    c.setFillColor(black)

                # Draw text with wrapping
                draw_wrapped_text(
                    c, text, cell_x, cell_y, cell_width, cell_height,
                    cards_per_page
                )

        page_card_index += 1
        card_count += 1

        # Start new page if needed
        if page_card_index >= cards_per_page:
            c.showPage()
            page_card_index = 0

    # Save PDF
    c.save()
    print(f"Generated {num_cards} bingo cards saved to: {output_file}")


def draw_wrapped_text(canvas, text, x, y, width, height, cards_per_page):
    """Draw text centered in cell with word wrapping."""
    # Calculate font size based on cell size and text length
    padding = 4
    available_width = width - 2 * padding
    available_height = height - 2 * padding

    # Start with a base font size
    if cards_per_page == 1:
        font_size = min(14, available_height / 3)
    elif cards_per_page == 2:
        font_size = min(10, available_height / 3)
    else:
        font_size = min(8, available_height / 3)

    # Reduce font size if text is long
    if len(text) > 20:
        font_size *= 0.8
    if len(text) > 40:
        font_size *= 0.8

    canvas.setFont("Helvetica", font_size)

    # Split text into lines
    lines = simpleSplit(text, "Helvetica", font_size, available_width)

    # Limit lines to fit in cell
    line_height = font_size * 1.2
    max_lines = int(available_height / line_height)
    lines = lines[:max_lines]

    # Calculate starting y position to center vertically
    total_text_height = len(lines) * line_height
    start_y = y + height / 2 + total_text_height / 2 - font_size / 2

    # Draw each line centered
    for i, line in enumerate(lines):
        text_y = start_y - i * line_height
        text_x = x + width / 2
        canvas.drawCentredString(text_x, text_y, line)


def load_phrases_from_csv(
    filepath: str,
    column: str | int = 0,
    has_header: bool = True,
) -> list[str]:
    """
    Load phrases from a CSV file.

    Args:
        filepath: Path to CSV file
        column: Column name (str) or index (int) containing phrases
        has_header: Whether CSV has a header row

    Returns:
        List of phrases
    """
    import csv

    phrases = []
    with open(filepath, 'r', encoding='utf-8') as f:
        if has_header:
            reader = csv.DictReader(f)
            # If column is an int, get the column name
            if isinstance(column, int):
                fieldnames = reader.fieldnames
                if fieldnames and column < len(fieldnames):
                    column = fieldnames[column]
                else:
                    raise ValueError(f"Column index {column} out of range")

            for row in reader:
                phrase = row.get(column, "").strip()
                if phrase:
                    phrases.append(phrase)
        else:
            reader = csv.reader(f)
            col_idx = column if isinstance(column, int) else 0
            for row in reader:
                if col_idx < len(row):
                    phrase = row[col_idx].strip()
                    if phrase:
                        phrases.append(phrase)

    if not phrases:
        raise ValueError(f"No phrases found in CSV file: {filepath}")

    print(f"Loaded {len(phrases)} phrases from {filepath}")
    return phrases


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(description="Generate bingo cards")
    parser.add_argument("--csv", help="Path to CSV file with phrases")
    parser.add_argument("--column", default="0",
                        help="Column name or index (default: 0)")
    parser.add_argument("--no-header", action="store_true",
                        help="CSV has no header row")
    parser.add_argument("--cards", type=int, default=10,
                        help="Number of cards (default: 10)")
    parser.add_argument(
        "--output", default="bingo_cards.pdf", help="Output filename")
    parser.add_argument("--title", default="BINGO",
                        help="Card title (default: BINGO)")
    parser.add_argument("--grid", type=int, default=5,
                        choices=[3, 4, 5], help="Grid size")
    parser.add_argument("--per-page", type=int, default=1,
                        choices=[1, 2, 4], help="Cards per page")
    parser.add_argument("--no-free-space",
                        action="store_true", help="Disable free space")
    parser.add_argument("--header-color", default="#4A90D9",
                        help="Header color (hex)")
    parser.add_argument("--table-header", action="store_true",
                        help="Include a header row with column titles")

    args = parser.parse_args()

    # Load phrases from CSV or use examples
    if args.csv:
        # Try to parse column as int, otherwise use as string
        try:
            column = int(args.column)
        except ValueError:
            column = args.column

        phrases = load_phrases_from_csv(
            args.csv,
            column=column,
            has_header=not args.no_header,
        )
    else:
        # Example phrases for demo
        phrases = [
            "Someone says 'synergy'",
            "Technical difficulties",
            "Can you hear me?",
            "You're on mute",
            "Let's take this offline",
            "Circle back",
            "Deep dive",
            "Low-hanging fruit",
            "Move the needle",
            "Touch base",
            "Think outside the box",
            "At the end of the day",
            "Going forward",
            "Best practices",
            "Win-win situation",
            "Paradigm shift",
            "Value proposition",
            "Core competency",
            "Stakeholder alignment",
            "Action items",
            "Bandwidth issues",
            "Let's unpack that",
            "Pivot strategy",
            "Drill down",
            "Game changer",
            "Scalable solution",
            "Leverage our assets",
            "Ecosystem play",
            "North star metric",
            "Move fast and break things",
        ]
        print("Using example phrases (provide --csv to use your own)")

    # Generate cards
    create_bingo_cards(
        phrases=phrases,
        num_cards=args.cards,
        output_file=args.output,
        title=args.title,
        free_space=not args.no_free_space,
        grid_size=args.grid,
        cards_per_page=args.per_page,
        header_color=args.header_color,
        table_header=args.table_header
    )
