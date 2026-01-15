# Team Scoreboard (TS)

A simple **Python terminal-based Team Scoreboard application** that allows you to manage two teams, add player runs, display scoreboards, and find the top scorer across both teams.

---

## Features

* Create **two teams** with custom names
* Add runs for players (runs accumulate if the player already exists)
* Display a **scoreboard** for both teams
* Show the **top scorer** across both teams
* Simple menu-driven interface

---

## How It Works

1. The user enters names for **Team 1** and **Team 2**
2. A menu is displayed with 4 options:

   * Add runs
   * Show scoreboard
   * Show top scorer
   * Exit
3. Player runs are stored using **Python dictionaries**
4. The program runs continuously until the user chooses to exit

---

## Sample Menu

```text
Choose an option:
1. Add runs
2. Show scoreboard
3. Show top scorer
4. Exit
```

---

## Functions Used

### `show(d1, d2, n1, n2)`

Displays the scoreboard of both teams.

### `showhigh(d1, d2)`

Finds and displays the top scorer from both teams combined.

---

## Technologies Used

* Python 3
* Dictionaries
* Loops & Conditional Statements
* Functions

---

## How to Run

1. Make sure Python is installed
2. Save the file as `scoreboard.py`
3. Run the program:

```bash
python scoreboard.py
```

---

## Learning Goals

* Practice Python dictionaries
* Understand function usage
* Improve logic building
* Build confidence with CLI programs

---

## Author

**Abdul Moiz**
Beginner Python Developer
Learning Git, GitHub, and Programming 🚀

---


