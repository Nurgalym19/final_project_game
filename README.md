# Ultimate Tic Tac Toe

Ultimate Tic Tac Toe is an advanced desktop version of the classic Tic Tac Toe game developed in Python using Tkinter.  
The project combines strategy gameplay, modern UI design, customizable settings, and a record tracking system.

The game was created as a complete GUI-based Python application with multiple modules and JSON data storage.

---

# Project Overview

This project is based on the "Ultimate Tic Tac Toe" concept.

Instead of a normal 3x3 board:
- the game contains a large 3x3 board
- every big cell contains another 3x3 board
- players must follow movement restrictions based on the previous move

The project includes:
- game logic
- graphical interface
- settings system
- save system
- records system
- player management
- board highlighting
- dynamic colors
- menu navigation

---

# Main Features

## Gameplay System

- 9x9 playable structure
- Nested 3x3 boards
- Turn-based gameplay
- Automatic turn switching
- Valid move checking
- Small board win detection
- Active board restriction system
- Free move mode if target board is full

---

## User Interface

- Modern dark neon design
- Main menu
- Settings menu
- Responsive buttons
- Active board highlighting
- Color previews
- Game over popups
- Restart button
- Main Menu button

---

## Settings System

Players can customize:
- X symbol color
- O symbol color
- Board color

All settings are applied dynamically during runtime.

---

## Records System

The game stores results in a JSON database.

Saved information includes:
- winner name
- game time
- date
- statistics

Features:
- automatic record saving
- top records display
- records reset button

---

# Game Rules

1. Player X starts first
2. The first move can be placed anywhere
3. The cell chosen determines the next large board
4. Example:
   - if a player moves in the top-right cell
   - the opponent must play in the top-right large board
5. If the required board is already full:
   - the player may move anywhere
6. The first player to win any small 3x3 board wins the game

---

# Technologies Used

## Programming Language

- Python 3

---

## GUI Library

- Tkinter

Used for:
- windows
- buttons
- labels
- dialogs
- frames
- color pickers
- menus

---

## Data Storage

- JSON

Used for:
- records saving
- statistics storage

---

## Python Modules Used

```python
tkinter
json
time
os
```

---

# Project Structure

```text
project/
│
├── main.py
├── game.py
├── settings.py
├── player.py
├── small_board.py
├── big_board.py
├── records.py
├── records.json
├── README.md
```

---

# File Descriptions

## main.py

Starts the application and launches the game window.

---

## game.py

Main game logic:
- board generation
- gameplay
- UI rendering
- move validation
- menu system
- settings system

---

## settings.py

Stores:
- colors
- UI constants
- theme configuration

---

## player.py

Player class:
- player name
- symbol
- player data

---

## small_board.py

Controls:
- small board logic
- move placement
- winner detection

---

## big_board.py

Controls:
- large board structure
- nested boards

---

## records.py

Handles:
- loading records
- saving records
- clearing records
- JSON operations

---

## records.json

Database file for:
- game history
- records
- statistics

---

# Installation

## Requirements

- Python 3.9 or newer

---

## Check Python Version

```bash
python --version
```

---

# How To Run

Open the project folder in VS Code.

Run:

```bash
py main.py
```

or:

```bash
python main.py
```

---

# Controls

| Action | Description |
|---|---|
| Left Mouse Click | Place symbol |
| Restart Button | Restart current game |
| Main Menu Button | Return to menu |
| Settings | Open customization menu |

---

# Game Flow

1. Open the game
2. Enter player names
3. Start playing
4. Follow active board rules
5. Win a small board
6. Save result automatically

---

# UI Design

The interface uses:
- dark background
- neon accent colors
- flat modern buttons
- large typography
- highlighted active areas

Inspired by modern cyber/neon game interfaces.

---

# Error Handling

The project includes:
- empty name validation
- invalid move protection
- full board checking
- occupied cell checking

---

# Future Improvements

Possible future updates:
- sound effects
- animations
- AI opponent
- online multiplayer
- difficulty levels
- fullscreen mode
- themes system
- music support

---

# Educational Purpose

This project demonstrates:
- Object-Oriented Programming
- GUI development
- Event-driven programming
- JSON file handling
- Modular project structure
- Game state management

---

# Author

Nurgalym Ermek , Alibi Nurzhigit, Madi Sapek

Developed with Python and Tkinter.
