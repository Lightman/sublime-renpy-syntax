# RenPy for Sublime Text 4

Modern **Ren'Py 8** (up to **8.6.2** / Python 3.12) syntax highlighting, Goto Symbol indexing, indentation rules, and context-aware completions for **Sublime Text 4**.

## Features

- **Full Ren'Py 8.6+ Syntax Highlighting** (`.rpy` and `.rpym`):
  - **Embedded Sublime Text 4 Python 3.12+** via `scope:source.python` for `python:`, `init [priority] python [early] [hide] [in store]:`, `translate <lang> python:`, and `$` one-line statements — **without** overriding or hijacking Sublime's built-in `.py` syntax.
  - **ATL & Model-Based Rendering:** All 101 Ren'Py 8.6 ATL properties, custom `u_*` shader uniforms, `gl_texture_*` sampler properties, 3D camera/stage properties, and all built-in warpers and events.
  - **Screen Language:** Full Ren'Py 8.6 screen property coverage, state/widget prefixes (`selected_hover_*`, `text_*`, `scrollbar_*`, `viewport_*`, `side_*`), modern displayables (`nearrect`, `dismiss`, `areapicker`, `showif`, `drag`/`draggroup`), inline `at transform:` blocks, and multi-line screen parameter lists.
  - **Style Language:** All 149 Ren'Py 8.6 style properties (including `textshader`, `font_features`, `shaper`, `emoji_font`, `altruby_style`) plus `is`, `take`, `clear`, `del`, and `variant`.
  - **LayeredImage DSL:** Full Ren'Py 8.4+ syntax including `when` boolean attribute expressions, `group multiple`, `if`/`elif`/`else`, `variant`/`prefix`, dashed/Unicode attribute names, and inline `at transform:` / `image:` ATL blocks.
  - **Automated Testing DSL (Ren'Py 8.5+):** `testsuite`, `testcase`, `setup`/`teardown`, `before`/`after` hooks, test actions, assertions, and properties.
  - **Dialogue, Text Tags & Interpolation:** `[expr!flags:spec]` Python interpolation and full text tag highlighting (`{color=#...}`, `{shader=...}`, `{feature:liga=1}`, `{a=jump:...}`, `{#comment}`, `{nw}`, `{p}`, `{w}`, etc.).
  - **Directives & i18n:** `rpy python 3`, `rpy monologue`, `init offset`, `define`/`default` priorities and `+=`/`|=` operators, `camera`, `show layer`, and `translate` blocks (`strings`, `python`, `style`, labels).
- **Goto Symbol (`Ctrl+R` / `Ctrl+Shift+R`):** Indexes `label`, `screen`, `transform`, `style`, `layeredimage`, `testcase`, `testsuite`, and Python `def`/`class` definitions inside embedded `python:` blocks.
- **Context-Aware Completions:** Scoped completions for Ren'Py statements, ATL/layeredimage, Screen Language, Text Tags, and Ren'Py 8.5 tests.

- **No conflicts with legacy packages:** If you previously installed the older `Renpy Language` package, uninstall it first to avoid duplicate `.rpy` entries in Sublime's syntax menu.
- **Note on `_ren.py` files:** Ren'Py 8.1+ `_ren.py` files are pure Python and automatically use Sublime Text's built-in Python syntax.

## Requirements

- **Sublime Text 4** (Build 4073+ recommended for completion icons/annotations; syntax highlighting works on Build 4000+).

## Installation

### Via Package Control (Recommended)
1. Open the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`).
2. Select **Package Control: Install Package**.
3. Search for **RenPy** and press Enter.

### Manual Installation
Clone or copy this repository into your Sublime Text `Packages` directory (`Preferences → Browse Packages...`) as a folder named `RenPy`.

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

When developing from a git clone installed as `Packages/RenPy` (note: `tests/` is excluded from Package Control releases via `.gitattributes`), open `tests/syntax_test_renpy.rpy` or any `tests/syntax_test_indent_*.rpy` file in Sublime Text 4 and run **Build (`Ctrl+Shift+B` → Syntax Tests)**.

## Credits & License

- Released under the [MIT License](LICENSE).
- Language keywords and property tables are synchronized with the official [`renpy/vscode-language-renpy`](https://github.com/renpy/vscode-language-renpy) grammar (MIT License).
