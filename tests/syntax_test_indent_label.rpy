# SYNTAX TEST reindent-unchanged "Packages/RenPy/RenPy.sublime-syntax"

label start:
    if (
        a
        and b
    ):
        "Indented line"
    elif b == "x:y":
        "Dedented elif"
    else:
        "Dedented else"
        menu:
            `Backtick choice`:
                pass
