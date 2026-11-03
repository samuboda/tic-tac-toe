<div align="center">

# ⭕ Tic-Tac-Toe v2 ✖️

### An unbeatable tic-tac-toe AI that looks at every possible future before it moves.

![Python](https://img.shields.io/badge/python-3.15+-3776AB?logo=python&logoColor=white)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
![AI](https://img.shields.io/badge/AI-minimax-8A2BE2)
![Purpose](https://img.shields.io/badge/purpose-learning-brightgreen)
![Use](https://img.shields.io/badge/use-free%20for%20everyone-blue)

</div>

---

## 📖 Table of contents

- [About](#-about)
- [Features](#-features)
- [Getting started](#-getting-started)
- [How to play](#-how-to-play)
- [How the AI works](#-how-the-ai-works)
- [Project structure](#-project-structure)
- [What I learned](#-what-i-learned)
- [Roadmap](#-roadmap)
- [Usage & license](#-usage--license)

---

## 💡 About

This is my **first Python project**, built purely for **learning purposes**, and one of the first steps on my way to becoming a **machine learning engineer**. 🚀

The goal was not just to make a game, but to understand how a computer can *"think ahead"*: the AI builds the complete game tree, every possible way the game can continue, and uses the **minimax algorithm** to pick its move. The result is an opponent that **never loses**.

Along the way I also learned to work like on a real project: packaging with **uv**, linting and formatting with **Ruff**, and version control with **Git**.

---

## ✨ Features

| | |
|---|---|
| 🧠 **Unbeatable AI** | Explores the full game tree with minimax, so the best you can get is a draw |
| 🌳 **Explicit game tree** | Every board state is a `Node` object with its own children and parent |
| 🖥️ **Terminal game** | Clean board drawn right in your terminal |
| 📦 **Modern tooling** | Packaged with uv, kept clean with Ruff, versioned with Git |
| 🪶 **Zero dependencies** | Pure Python, nothing extra to install |

---

## 🚀 Getting started

### Prerequisites

The only thing you need is **[uv](https://docs.astral.sh/uv/)**. uv takes care of everything else, even downloading the right Python version for you.

<details>
<summary><b>📥 Install uv</b> (click to expand)</summary>

<br>

**macOS / Linux**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**macOS with Homebrew**
```bash
brew install uv
```

**Windows (PowerShell)**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Check that it worked:
```bash
uv --version
```

</details>

### ▶️ Run the game

1. Open the project folder in your terminal:
   ```bash
   cd tictactoev2
   ```
2. Start the game:
   ```bash
   uv run tictactoev2
   ```

That's it! The first run may take a moment while uv sets up the environment. 🎉

---

## 🎮 How to play

You play against the AI, and **you always move first**.

| Symbol | Player |
|:---:|---|
| `o` | 🙋 You |
| `*` | 🤖 The AI |

On your turn, the game asks for a **column** first and then a **row**, both numbered **1 to 3**:

| | Column 1 | Column 2 | Column 3 |
|---|:---:|:---:|:---:|
| **Row 1** | `1` `1` | `2` `1` | `3` `1` |
| **Row 2** | `1` `2` | `2` `2` | `3` `2` |
| **Row 3** | `1` `3` | `2` `3` | `3` `3` |

### Example

Taking the center (column 2, row 2), the AI answers by taking a corner:

```text
|   |   |   |
|   |   |   |
|   |   |   |

column -> 2
row -> 2
|   |   |   |
|   | o |   |
|   |   | * |

column ->
```

Get three in a row, a column or a diagonal to win... if you can. 😏

---

## 🧠 How the AI works

Every time it's the AI's turn, it does three things:

**1. 🌳 Build the tree.** Starting from the current board, it creates a `Node` for every possible move, then every possible answer to that move, and so on, until each branch ends in a win, a loss or a draw.

**2. 🏷️ Score the endings.** Every finished game gets a score:

| Outcome | Score |
|---|:---:|
| 🤖 AI wins | `+1` |
| 🤝 Draw | `0` |
| 🙋 You win | `-1` |

**3. ⬆️ Pass the scores back up.** Going back up the tree, each node takes the best score of its children, from the point of view of whoever is moving there:

- On the AI's turn, it takes the **maximum** (the AI is the *maximizer*).
- On your turn, it takes the **minimum** (it assumes you play perfectly, as the *minimizer*).

The AI then plays the move whose branch has the highest score.

```mermaid
graph TD
    R["🤖 AI to move<br/>picks MAX"] --> A["Move A<br/>score 0"]
    R --> B["Move B<br/>score +1 ✅"]
    R --> C["Move C<br/>score -1"]
    B --> B1["🙋 You to move<br/>picks MIN"]
    B1 --> L1["🤖 AI wins<br/>+1"]
    B1 --> L2["🤖 AI wins<br/>+1"]
```

Because it assumes you always play your best move, the AI can never be surprised, which is why it never loses.

---

## 📁 Project structure

```text
tictactoev2/
├── 📄 pyproject.toml       # project config & the `tictactoev2` command
├── 📄 uv.lock              # locked environment
├── 📄 README.md            # you are here 👋
└── 📂 src/
    └── 📂 tictactoev2/
        ├── 🐍 __init__.py  # entry point: main() starts the game
        ├── 🐍 game.py      # game loop, player input, turns
        └── 🐍 node.py      # Node class: board state, win check, tree search
```

---

## 🎓 What I learned

- ✅ Setting up a Python package with **uv** (`src` layout, entry points, `uv run`)
- ✅ How Python **imports, modules and packages** work
- ✅ **Classes and objects**: one `Node` per board state
- ✅ **Recursion** to build and walk a tree
- ✅ The **minimax algorithm**: maximizer vs. minimizer
- ✅ **Debugging**: reading tracebacks and finding logic bugs
- ✅ Linting and formatting with **Ruff**
- ✅ Version control and branching with **Git**

---

## 🗺️ Roadmap

Ideas for the future:

- [ ] ⚡ Make faster wins worth more, so the AI always takes the quickest win
- [ ] ♻️ Share identical board states between branches to make the tree much smaller
- [ ] ✂️ Simplify the win check with a list of the 8 winning lines
- [ ] 🧪 Add tests with `pytest` that prove the AI never loses
- [ ] 🎨 A nicer interface (colors, or even a GUI)

---

## 📜 Usage & license

This project was made **for learning purposes only**.

**Everybody is free to use it**: copy it, change it, learn from it, or build on top of it. No permission needed. 🙌

---

<div align="center">

Made with ❤️, ☕ and a lot of tracebacks by **Samu**

⭐ If this helped you learn something, feel free to leave a star!

</div>
