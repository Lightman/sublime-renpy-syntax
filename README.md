# RenPy for Sublime Text 4

Modern **Ren'Py 8** (up to **8.6.2**) syntax highlighting, indentation, Goto Symbol indexing, and context-aware completions for **Sublime Text 4**.

## Features

- **Ren'Py 8.6+ Syntax Highlighting** (`.rpy`, `.rpym`): Covers core statements, ATL & shaders, Screen and Style languages, LayeredImage (`when`, `group multiple`), the Ren'Py 8.5+ testing DSL (`testsuite`/`testcase`), dialogue, text tags, interpolation, and translations.
- **Native Embedded Python:** Uses Sublime Text 4's built-in Python syntax for `python:` blocks and `$` statements without overriding `.py` files.
- **Context-Aware Completions:** Scoped completions for Ren'Py statements, ATL, Screen Language, LayeredImage, text tags, and tests.
- **Smart Indentation & Comments:** Indentation rules and comment toggling for both Ren'Py blocks and embedded Python.
- **Goto Symbol (`Ctrl+R` / `Ctrl+Shift+R`):** Indexes labels, screens, transforms, styles, layeredimages, tests, and embedded Python `def`/`class` definitions.

## Requirements

- **Sublime Text 4** (Build 4107+ required for syntax version 2 and completion annotations).

## Installation

### Via Package Control (Recommended)
1. Open the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`).
2. Select **Package Control: Install Package**.
3. Search for **RenPy** and press Enter.

### Manual Installation
1. Download the **Source code (zip)** from the [latest release](https://github.com/Lightman/sublime-renpy-syntax/releases/latest).
2. Open Sublime Text's `Packages` directory (`Preferences → Browse Packages...`).
3. Extract the archive into `Packages` and rename the extracted folder to `RenPy`.

*(Alternatively, `git clone` this repository directly into `Packages/RenPy`.)*

> **Note:** If you previously installed the older `Renpy Language` package, uninstall it first to avoid duplicate `.rpy` entries. Ren'Py 8.1+ `_ren.py` files are pure Python and automatically use Sublime Text's built-in Python syntax.

## Optional Key Bindings

Per Package Control guidelines, this package does not define active key bindings by default. If you want shortcuts for wrapping dialogue in Ren'Py text tags, add entries like these to `Preferences → Key Bindings`:

```json
[
    {
        "keys": ["ctrl+alt+b"],
        "command": "insert_snippet",
        "args": { "contents": "{b}${0:$SELECTION}{/b}" },
        "context": [{ "key": "selector", "operator": "equal", "operand": "source.renpy string.quoted.double.renpy, source.renpy string.quoted.single.renpy" }]
    },
    {
        "keys": ["ctrl+alt+i"],
        "command": "insert_snippet",
        "args": { "contents": "{i}${0:$SELECTION}{/i}" },
        "context": [{ "key": "selector", "operator": "equal", "operand": "source.renpy string.quoted.double.renpy, source.renpy string.quoted.single.renpy" }]
    }
]
```

## Running Syntax Tests

When developing from a git clone installed as `Packages/RenPy` (note: `tests/` is excluded from Package Control releases via `.gitattributes`), open `RenPy.sublime-syntax` (to run all test suites) or any `tests/syntax_test_*.rpy` file in Sublime Text 4 and run **Build (`Ctrl+Shift+B` → Syntax Tests)**.

## Credits & License

- Released under the [MIT License](LICENSE).
- Language keywords and property tables are synchronized with the official [`renpy/vscode-language-renpy`](https://github.com/renpy/vscode-language-renpy) grammar (MIT License).
