# SYNTAX TEST "Packages/RenPy/RenPy.sublime-syntax"

label chapter.intro:
#     @@@@@@@@@@@@@ definition
    jump other_label
    call screen hud_overlay

screen hud_overlay():
#      @@@@@@@@@@@ definition
    pass

transform slow_fade:
#         @@@@@@@@@ definition
    on custom_event:
        alpha 0.5

style custom_btn is default:
#     @@@@@@@@@@ definition
    take base_style

layeredimage hero:
#            @@@@ definition
    group outfit:
        attribute casual:
            "hero_casual.png"

layeredimage side eileen:
#            @@@@@@@@@@@ definition
    always:
        "side_eileen.png"

testsuite core_suite:
#         @@@@@@@@@@ definition
    testcase boot_test:
#            @@@@@@@@@ definition
        pass
