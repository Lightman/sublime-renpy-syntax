# SYNTAX TEST reindent-unchanged "Packages/RenPy/RenPy.sublime-syntax"

init python:
    def f(
        c="#fff",
        val=1,
    ) -> int:
        case = "foo:bar"
        data = {
            "items": [
                1,
                2,
            ],
        }
        match val:
            # comment before first case
            case 1:
                x = 1
            case 2:
                x = 2
                return x
