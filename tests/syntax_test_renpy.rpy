# SYNTAX TEST "Packages/RenPy/RenPy.sublime-syntax"

#region Directives & Init
# <- comment.line.number-sign.renpy punctuation.definition.tag.region.renpy
# TODO: check codetag highlighting
# ^^^^ keyword.codetag.notation.renpy

rpy python 3
#^^ keyword.declaration.directive.renpy
#   ^^^^^^ keyword.declaration.python.renpy
#          ^ constant.numeric.integer.renpy

rpy monologue double
#^^ keyword.declaration.directive.renpy
#   ^^^^^^^^^ keyword.other.monologue.renpy
#             ^^^^^^ constant.language.renpy

init offset = -1
#^^^ keyword.declaration.init.renpy
#    ^^^^^^ keyword.other.offset.renpy
#           ^ keyword.operator.assignment.renpy
#             ^^ constant.numeric.integer.renpy

#endregion

# --- Python Blocks (embedded ST4 Python 3.12+) ---

init -10 python early hide in my_store.sub:
#^^^ keyword.declaration.init.renpy
#    ^^^ constant.numeric.integer.renpy
#        ^^^^^^ keyword.declaration.python.renpy
#               ^^^^^ storage.modifier.renpy
#                     ^^^^ storage.modifier.renpy
#                          ^^ keyword.control.flow.in.renpy
#                             ^^^^^^^^^^^^ entity.name.namespace.renpy
#                                         ^ punctuation.section.block.begin.renpy
    def check_state(val):
#   ^^^ meta.embedded.block.python source.python keyword.declaration.function.python
        match val:
#       ^^^^^ meta.embedded.block.python source.python keyword.control.conditional.match.python
            case x if (n := len(x)) > 0:
#           ^^^^ meta.embedded.block.python source.python keyword.control.conditional.case.python
#                        ^^ meta.embedded.block.python source.python keyword.operator.assignment.inline.python
                return n

# --- Define & Default (including priority, +=, |=, multi-line) ---

define -1 e = Character(
#^^^^^ keyword.declaration.renpy
#      ^^ constant.numeric.integer.renpy
#         ^ entity.name.variable.renpy
#           ^ keyword.operator.assignment.renpy
#             ^^^^^^^^^ support.function.renpy
    "Eileen",
#   ^^^^^^^^ string.quoted.double.python
    color="#c8ffc8",
#   ^^^^^ variable.parameter.keyword-argument.python
)

define config.layers += ["overlay_fx"]
#^^^^^ keyword.declaration.renpy
#      ^^^^^^^^^^^^^ entity.name.variable.renpy
#                    ^^ keyword.operator.assignment.renpy

default persistent.unlocked = False
#^^^^^^ keyword.declaration.renpy
#       ^^^^^^^^^^^^^^^^^^^ entity.name.variable.renpy
#                             ^^^^^ constant.language.python

define persistent.flags["intro"] = 1
#^^^^^ keyword.declaration.renpy
#      ^^^^^^^^^^^^^^^^^^^^^^^^^ entity.name.variable.renpy
#                                ^ keyword.operator.assignment.renpy

# --- Labels, Dialogue, Text Tags, Interpolation & Story Flow ---

label start(chapter=1):
#^^^^ storage.type.function.label.renpy
#     ^^^^^ entity.name.function.label.builtin.renpy
#           ^^^^^^^ variable.parameter.python
#                   ^ constant.numeric.integer.decimal.python
    $ score = (10 + 5)
#   ^ keyword.operator.python.renpy
#     ^^^^^ meta.embedded.line.python source.python

    camera:
#   ^^^^^^ keyword.control.flow.camera.renpy
        perspective True
#       ^^^^^^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
#                   ^^^^ meta.block.atl.renpy constant.language.python
        zpos 100
#       ^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

    show layer master:
#   ^^^^ keyword.control.flow.show.renpy
#        ^^^^^ keyword.control.flow.renpy
        blur 4.0
#       ^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

    show eileen happy at left with dissolve
#   ^^^^ keyword.control.flow.show.renpy
#                     ^^ keyword.control.flow.renpy
#                             ^^^^ keyword.control.flow.renpy

    play music "audio/theme.ogg" fadein 1.5 loop
#   ^^^^ keyword.control.flow.audio.renpy
#        ^^^^^ support.type.audio.channel.renpy
#                                ^^^^^^ variable.parameter.audio.renpy
#                                           ^^^^ variable.parameter.audio.renpy

    voice sustain
#   ^^^^^ keyword.other.voice.renpy
#         ^^^^^^^ keyword.control.flow.renpy

    e happy @ blush "Hello [player.name!u], {shader=jitter}{color=#ff8800}welcome{/color}{/shader}! {feature:liga=1}fi{/feature}{#intro}"
#   ^ variable.other.character.renpy
#     ^^^^^ entity.name.tag.attribute.renpy
#           ^ keyword.operator.temporary-attribute.renpy
#             ^^^^^ entity.name.tag.attribute.renpy
#                          ^ punctuation.section.interpolation.begin.renpy
#                                      ^ punctuation.definition.interpolation.flags.renpy
#                                       ^ storage.modifier.flag.renpy
#                                        ^ punctuation.section.interpolation.end.renpy
#                                           ^ punctuation.definition.tag.begin.renpy
#                                            ^^^^^^ entity.name.tag.renpy
#                                                           ^^^^^ entity.name.tag.renpy
#                                                                 ^^^^^^^ constant.other.color.rgb-value.renpy
#                                                                                                    ^^^^^^^ entity.name.tag.renpy
#                                                                                                            ^^^^ entity.other.attribute-name.renpy
#                                                                                                                                ^^^^^^ comment.block.tag.renpy

    extend " And more text! \[not_interp\] \{not_tag\}{nw}"
#   ^^^^^^ keyword.other.extend.renpy
#                           ^^ constant.character.escape.renpy
#                                          ^^ constant.character.escape.renpy
#                                                      ^^ entity.name.tag.renpy

    pause .5
#   ^^^^^ keyword.control.flow.renpy
#         ^^ constant.numeric.float.python

    menu choice_hub:
#   ^^^^ keyword.control.flow.menu.renpy
#        ^^^^^^^^^^ entity.name.function.menu.renpy
        set visited_choices
#       ^^^ keyword.other.set.renpy
        "Go left" if score > 5:
#       ^^^^^^^^^ meta.menu.option.renpy string.quoted.double.renpy
#                 ^^ meta.menu.option.renpy keyword.control.conditional.renpy
            jump .left_branch
#           ^^^^ keyword.control.flow.jump.renpy
#                ^ punctuation.accessor.dot.renpy
#                 ^^^^^^^^^^^ variable.function.label.renpy
            jump next_scene
#           ^^^^ keyword.control.flow.jump.renpy
#                ^^^^^^^^^^ variable.function.label.renpy

    call screen confirm_dialog(msg="Done?") nopredict with fade
#   ^^^^ keyword.control.flow.call.renpy
#        ^^^^^^ keyword.other.screen.renpy
#               ^^^^^^^^^^^^^^ variable.function.screen.renpy
#                                           ^^^^^^^^^ keyword.control.flow.renpy
#                                                     ^^^^ keyword.control.flow.renpy

label .left_branch:
#^^^^ storage.type.function.label.renpy
#     ^ punctuation.accessor.dot.renpy
#      ^^^^^^^^^^^ entity.name.function.label.renpy
    nvl clear
#   ^^^ keyword.other.nvl.renpy
#       ^^^^^ keyword.control.flow.renpy
    return

# --- Transform & ATL (Shaders, Uniforms, Warpers) ---

transform -1 custom.fx(strength=1.0):
#^^^^^^^^ storage.type.transform.renpy
#         ^^ constant.numeric.integer.renpy
#            ^^^^^^^^^ entity.name.type.transform.renpy
#                      ^^^^^^^^ variable.parameter.python
    shader "my.ripple"
#   ^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    mesh True
#   ^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    u_strength strength
#   ^^^^^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    gl_texture_wrap_tex0 (renpy.GL_REPEAT, renpy.GL_REPEAT)
#   ^^^^^^^^^^^^^^^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    parallel:
#   ^^^^^^^^ meta.block.atl.renpy keyword.control.flow.atl.renpy
        easein_quad 0.5 zoom 1.2 rotate 15
#       ^^^^^^^^^^^ meta.block.atl.renpy support.function.warper.atl.renpy
#                       ^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
#                                ^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    on hover:
#   ^^ meta.block.atl.renpy keyword.control.flow.on.renpy
#      ^^^^^ meta.block.atl.renpy support.function.event.renpy
        linear 0.2 alpha 0.8
#       ^^^^^^ meta.block.atl.renpy support.function.warper.atl.renpy
#                  ^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

# --- Screen Language (Ren'Py 8.0+ widgets & properties) ---

screen popup_menu(
#^^^^^ storage.type.screen.renpy
#      ^^^^^^^^^^ entity.name.function.screen.renpy
    title="Options",
#   ^^^^^ variable.parameter.python
    pos=(0.5, 0.5),
#   ^^^ variable.parameter.python
):
    modal True
#   ^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy
    layer "screens"
#   ^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy
    roll_forward False
#   ^^^^^^^^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy

    dismiss action Hide("popup_menu")
#   ^^^^^^^ meta.block.screen.renpy keyword.other.screen.renpy
#           ^^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy
#                  ^^^^ meta.block.screen.renpy support.function.renpy

    nearrect:
#   ^^^^^^^^ meta.block.screen.renpy keyword.other.screen.renpy
        focus "anchor_btn"
#       ^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy
        frame:
            vbox:
                text title textshader "typewriter"
#               ^^^^ meta.block.screen.renpy keyword.other.screen.renpy
#                          ^^^^^^^^^^ meta.block.screen.renpy support.type.property-name.screen.renpy
                textbutton "Sync" action Sync()
#               ^^^^^^^^^^ meta.block.screen.renpy keyword.other.screen.renpy
#                                        ^^^^ meta.block.screen.renpy support.function.renpy
                use nav at transform:
#               ^^^ meta.block.screen.renpy keyword.other.screen.renpy
#                       ^^ meta.block.screen.renpy keyword.control.flow.at.renpy
#                          ^^^^^^^^^ meta.block.screen.renpy storage.type.transform.renpy
                    alpha 0.9
#                   ^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

# --- Style Language (Ren'Py 8.3/8.4 properties & clauses) ---

style fancy_text is default:
#^^^^ storage.type.style.renpy
#     ^^^^^^^^^^ entity.name.type.style.renpy
#                ^^ keyword.other.style.renpy
#                   ^^^^^^^ entity.name.type.style.base.renpy
    take dialogue
#   ^^^^ meta.block.style.renpy keyword.other.style.renpy
#        ^^^^^^^^ meta.block.style.renpy entity.name.type.style.base.renpy
    del outlines
#   ^^^ meta.block.style.renpy keyword.other.style.renpy
#       ^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy
    textshader "dissolve"
#   ^^^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy
    font_features {"liga": 1}
#   ^^^^^^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy
    selected_hover_color "#ffcc00"
#   ^^^^^^^^^^^^^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy

# --- LayeredImage (Ren'Py 8.4 `when`, `group multiple`, inline ATL) ---

layeredimage eileen:
#^^^^^^^^^^^ storage.type.layeredimage.renpy
#            ^^^^^^ entity.name.type.layeredimage.renpy
    always:
#   ^^^^^^ meta.block.layeredimage.renpy keyword.control.flow.layeredimage.renpy
        "eileen_base.png"

    group multiple accessories:
#   ^^^^^ meta.block.layeredimage.renpy keyword.declaration.group.renpy
#         ^^^^^^^^ meta.block.layeredimage.renpy storage.modifier.renpy
#                  ^^^^^^^^^^^ meta.block.layeredimage.renpy entity.name.type.layeredimage.group.renpy
        attribute glasses-red when happy and not sleeping:
#       ^^^^^^^^^ meta.block.layeredimage.renpy keyword.declaration.attribute.renpy
#                 ^^^^^^^^^^^ meta.block.layeredimage.renpy entity.name.type.layeredimage.attribute.renpy
#                             ^^^^ meta.block.layeredimage.renpy keyword.control.conditional.when.renpy
#                                  ^^^^^ meta.block.layeredimage.renpy entity.name.type.layeredimage.attribute.renpy
#                                        ^^^ meta.block.layeredimage.renpy keyword.operator.logical.renpy
#                                            ^^^ meta.block.layeredimage.renpy keyword.operator.logical.renpy
#                                                ^^^^^^^^ meta.block.layeredimage.renpy entity.name.type.layeredimage.attribute.renpy
            "eileen_glasses.png"
            at transform:
#           ^^ meta.block.layeredimage.renpy keyword.control.flow.at.renpy
#              ^^^^^^^^^ meta.block.layeredimage.renpy storage.type.transform.renpy
                yoffset -2
#               ^^^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

# --- Translate Blocks ---

translate french strings:
#^^^^^^^^ keyword.declaration.translate.renpy
#         ^^^^^^ entity.name.type.language.renpy
#                ^^^^^^^ keyword.other.translate.renpy
    old "Start"
#   ^^^ meta.block.translate.strings.renpy keyword.other.translate.renpy
    new "Commencer"
#   ^^^ meta.block.translate.strings.renpy keyword.other.translate.renpy

translate french python:
#^^^^^^^^ keyword.declaration.translate.renpy
#         ^^^^^^ entity.name.type.language.renpy
#                ^^^^^^ keyword.declaration.python.renpy
    gui.text_font = "DejaVuSans.ttf"
#   ^^^ meta.embedded.block.python source.python

# --- Automated Testing DSL (Ren'Py 8.5+) ---

testsuite smoke_tests:
#^^^^^^^^ storage.type.test.renpy
#         ^^^^^^^^^^^ entity.name.function.test.renpy
    before testcase:
#   ^^^^^^^^^^^^^^^ meta.block.test.renpy storage.type.test.renpy
        run MainMenu(confirm=False)
#       ^^^ meta.block.test.renpy keyword.control.test.renpy

    testcase play_intro:
#   ^^^^^^^^ meta.block.test.renpy storage.type.test.renpy
#            ^^^^^^^^^^ meta.block.test.renpy entity.name.function.test.renpy
        click "Start"
#       ^^^^^ meta.block.test.renpy keyword.control.test.renpy
        advance until label "start"
#       ^^^^^^^ meta.block.test.renpy keyword.control.test.renpy
#               ^^^^^ meta.block.test.renpy keyword.other.test.renpy
#                     ^^^^^ meta.block.test.renpy keyword.other.test.renpy
        assert screen "say"
#       ^^^^^^ meta.block.test.renpy keyword.control.test.renpy
#              ^^^^^^ meta.block.test.renpy keyword.other.test.renpy
        screenshot "intro.png" max_pixel_difference 0.01
#       ^^^^^^^^^^ meta.block.test.renpy keyword.control.test.renpy
#                              ^^^^^^^^^^^^^^^^^^^^ meta.block.test.renpy support.type.property-name.test.renpy

# --- Regression Tests (C1, C2, M2, M4, M5, M6, m1-m7) ---

init python:
    doc = """
unindented line inside python docstring
"""
#^^ meta.embedded.block.python source.python string.quoted.double.block.python
    after_doc = 1
#   ^^^^^^^^^ meta.embedded.block.python source.python

define x[a[0]] = 1
#^^^^^ keyword.declaration.renpy
#      ^^^^^^^ entity.name.variable.renpy

label regressions:
#^^^^ storage.type.function.label.renpy
#     ^^^^^^^^^^^ entity.name.function.label.renpy
    $ total = 1 + \
        2
#       ^ meta.embedded.line.python source.python meta.number.integer.decimal.python constant.numeric.value.python

    if n := 10:
#   ^^ keyword.control.flow.renpy
#        ^^ keyword.operator.python
#             ^ punctuation.section.block.begin.renpy
        pass

    e "Multiline non-triple string
#   ^ variable.other.character.renpy
        {color=#f00}continues cleanly{/color}" id line_01
#       ^ string.quoted.double.renpy meta.tag.color.renpy punctuation.definition.tag.begin.renpy
#              ^^^^ string.quoted.double.renpy meta.tag.color.renpy constant.other.color.rgb-value.renpy
#                                              ^^ keyword.control.flow.renpy

    e "Timed {nw=2}, {=mystyle}styled{/}, {a=show:my_screen}open{/a}"
#            ^ meta.tag.renpy punctuation.definition.tag.begin.renpy
#             ^^ meta.tag.renpy entity.name.tag.renpy
#                ^ meta.tag.renpy constant.numeric.renpy
#                     ^ meta.tag.style.renpy punctuation.separator.key-value.renpy
#                      ^^^^^^^ meta.tag.style.renpy entity.name.type.style.base.renpy
#                                            ^^^^ meta.tag.anchor.renpy keyword.control.flow.renpy
#                                                 ^^^^^^^^^ meta.tag.anchor.renpy variable.function.screen.renpy

    e "Unclosed [foo
        still string not interpolation"
#       ^^^^^ string.quoted.double.renpy - meta.interpolation.renpy

    play music "a.ogg" channel custom_ch fadein 0.5
#   ^^^^ keyword.control.flow.audio.renpy
#                      ^^^^^^^ variable.parameter.audio.renpy

    show screen expression scr_name onlayer master zorder 5
#   ^^^^ keyword.control.flow.show.renpy
#        ^^^^^^ keyword.other.screen.renpy
#               ^^^^^^^^^^ keyword.control.flow.renpy
#                                   ^^^^^^^ keyword.control.flow.renpy
#                                                  ^^^^^^ keyword.control.flow.renpy

    call screen expression scr_name onlayer master zorder 10
#   ^^^^ keyword.control.flow.call.renpy
#        ^^^^^^ keyword.other.screen.renpy
#               ^^^^^^^^^^ keyword.control.flow.renpy
#                                   ^^^^^^^ keyword.control.flow.renpy
#                                                  ^^^^^^ keyword.control.flow.renpy

    hide screen expression scr_name
#   ^^^^ keyword.control.flow.hide.renpy
#        ^^^^^^ keyword.other.screen.renpy
#               ^^^^^^^^^^ keyword.control.flow.renpy

    menu:
        "Choice #1: Do thing" if True:
#       ^^^^^^^^^^^^^^^^^^^^^ meta.menu.option.renpy string.quoted.double.renpy
#                             ^^ meta.menu.option.renpy keyword.control.conditional.renpy
            pass

transform inherit_test:
    inherit pos, alpha
#   ^^^^^^^ meta.block.atl.renpy keyword.control.flow.atl.renpy

translate french python early hide in store.i18n:
#^^^^^^^^ keyword.declaration.translate.renpy
#         ^^^^^^ entity.name.type.language.renpy
#                ^^^^^^ keyword.declaration.python.renpy
#                       ^^^^^ storage.modifier.renpy
#                             ^^^^ storage.modifier.renpy
#                                  ^^ keyword.control.flow.in.renpy
#                                     ^^^^^^^^^^ entity.name.namespace.renpy
    translated_flag = True
#   ^^^^^^^^^^^^^^^ meta.embedded.block.python source.python

# --- Final Review Regression Tests (C1, C2, M1-M8, Minors) ---

init python:
    doc = """
Hello
if you continue
return to start
"quoted line"
"""
#^^ meta.embedded.block.python source.python string.quoted.double.block.python
    after_doc = 42
#   ^^^^^^^^^ meta.embedded.block.python source.python

label after_py_docstring:
#^^^^ storage.type.function.label.renpy - meta.embedded - string
#     ^^^^^^^^^^^^^^^^^^ entity.name.function.label.renpy
    python:
        x = 1
    """Monologue right after python block"""
#   ^^^ string.quoted.triple.double.renpy - meta.embedded
    python:
        y = 2
    character.e "Dotted speaker after python"
#   ^^^^^^^^^^^ variable.other.character.renpy - meta.embedded
#               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ string.quoted.double.renpy

    $ ectc = Character(
#   ^ keyword.operator.python.renpy
        "Eileen",
#       ^^^^^^^^ meta.embedded.line.python source.python string.quoted.double.python
        color=(200, 255, 200, 255),
#       ^^^^^ meta.embedded.line.python source.python
    )
    $ backslash_comment = 1 # C:\
#                             ^^^ meta.embedded.line.python source.python comment.line.number-sign.python
    $ unclosed_str = "oops
    e "Recovers after unclosed one-line python string"
#   ^ variable.other.character.renpy - meta.embedded - source.python
#     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ string.quoted.double.renpy - meta.embedded
    r"Raw narrator text"
#   ^ storage.type.string.renpy - variable.other.character.renpy
#    ^^^^^^^^^^^^^^^^^^^ string.quoted.double.renpy
    store.chars.alice "Custom dotted store speaker"
#   ^^^^^^^^^^^^^^^^^ variable.other.character.renpy
    e `Escaped backtick \` stays inside string`
#                       ^^ string.quoted.backtick.renpy constant.character.escape.renpy
#                          ^^^^^ string.quoted.backtick.renpy
    e "Hex without hash {color=ff0000}red{/color}" (multiple=2)
#                              ^^^^^^ meta.tag.color.renpy constant.other.color.rgb-value.renpy
#                                                   ^^^^^^^^ variable.parameter.keyword-argument.python
#                                                           ^ keyword.operator.assignment.python
    menu:
        "Caption with comment:" # Note: not a choice
#       ^^^^^^^^^^^^^^^^^^^^^^^ string.quoted.double.renpy - meta.menu.option.renpy
        "Real choice":
#       ^^^^^^^^^^^^^ meta.menu.option.renpy string.quoted.double.renpy
            pass

init python hide early in Namespace:
#^^^ keyword.declaration.init.renpy
#    ^^^^^^ keyword.declaration.python.renpy
#           ^^^^ storage.modifier.renpy
#                ^^^^^ storage.modifier.renpy
#                      ^^ keyword.control.flow.in.renpy
#                         ^^^^^^^^^ entity.name.namespace.renpy
    def non_canonical_order(name):
#   ^^^ meta.embedded.block.python source.python keyword.declaration.function.python
        return name

translate french python hide early in store.i18n:
#^^^^^^^^ keyword.declaration.translate.renpy
#                ^^^^^^ keyword.declaration.python.renpy
#                       ^^^^ storage.modifier.renpy
#                            ^^^^^ storage.modifier.renpy
#                                     ^^^^^^^^^^ entity.name.namespace.renpy
    x = 1
#   ^ meta.embedded.block.python source.python

style selected_props_test:
    selected_color "#ff0"
#   ^^^^^^^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy
    del selected_background
#   ^^^ meta.block.style.renpy keyword.other.style.renpy
#       ^^^^^^^^^^^^^^^^^^^ meta.block.style.renpy support.type.property-name.style.renpy

screen param_and_widget_test(title: str = "Menu", scroll=None, active=True, val=my_const):
#                            ^^^^^ variable.parameter.python
#                                   ^^^ - variable.parameter.python
#                                                 ^^^^^^ variable.parameter.python
#                                                        ^^^^ constant.language.python - variable.parameter.python
#                                                              ^^^^^^ variable.parameter.python
#                                                                     ^^^^ constant.language.python - variable.parameter.python
#                                                                           ^^^ variable.parameter.python
#                                                                               ^^^^^^^^ - variable.parameter.python
    textbutton "OK":
        default True
#       ^^^^^^^ meta.block.screen.renpy support.type.property-name.screen.renpy - keyword.declaration.renpy
    input value ScreenVariableInputValue("name")
#               ^^^^^^^^^^^^^^^^^^^^^^^^ meta.block.screen.renpy support.function.renpy
    text _("Hello {color=#ff0}world{/color} [player]")
#        ^ meta.block.screen.renpy support.function.translate.renpy
#                 ^ meta.block.screen.renpy string.quoted.double.renpy meta.tag.color.renpy punctuation.definition.tag.begin.renpy
#                                           ^ meta.block.screen.renpy string.quoted.double.renpy punctuation.section.interpolation.begin.renpy
    frame:
        has vbox at transform:
#       ^^^ meta.block.screen.renpy keyword.other.screen.renpy
#                ^^ meta.block.screen.renpy keyword.control.flow.at.renpy
#                   ^^^^^^^^^ meta.block.screen.renpy storage.type.transform.renpy
            alpha 0.5
#           ^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

layeredimage when_and_group_test:
    group image:
#   ^^^^^ meta.block.layeredimage.renpy keyword.declaration.group.renpy - meta.block.atl.renpy
#         ^^^^^ meta.block.layeredimage.renpy entity.name.type.layeredimage.group.renpy - meta.block.atl.renpy
        attribute happy:
#       ^^^^^^^^^ meta.block.layeredimage.renpy keyword.declaration.attribute.renpy - meta.block.atl.renpy
            "eileen_happy.png"
    attribute glasses when (happy or sad) at transform:
#                     ^^^^ keyword.control.conditional.when.renpy
#                                         ^^ keyword.control.flow.at.renpy
#                                            ^^^^^^^^^ storage.type.transform.renpy
        alpha 0.5
#       ^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy
    attribute hat when (happy or sad) default:
#                                     ^^^^^^^ keyword.other.layeredimage.renpy - meta.layeredimage.when.renpy
        "hat.png"
    attribute coat when (happy or sad) pos (10, 20):
#                                      ^^^ entity.other.attribute-name.atl.renpy - entity.name.type.layeredimage.attribute.renpy
        "coat.png"
    attribute scar when at-home:
#                       ^^^^^^^ meta.layeredimage.when.renpy entity.name.type.layeredimage.attribute.renpy
        "scar.png"
    attribute mask "#1" at transform:
#                       ^^ keyword.control.flow.at.renpy
#                          ^^^^^^^^^ storage.type.transform.renpy
        zoom 0.9
#       ^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

# --- Audit Regression Tests ---

define cont_str = "hello \
world"
#^^^^ string.quoted.double.python
#    ^ string.quoted.double.python punctuation.definition.string.end.python

define unclosed_dbl_bs = "oops\\
#                             ^^ string.quoted.double.python constant.character.escape.python
label after_unclosed_bs:
#^^^^ storage.type.function.label.renpy - string
#     ^^^^^^^^^^^^^^^^^ entity.name.function.label.renpy
    pass

define comment_bs = 1 # C:\
label after_comment_bs:
#^^^^ storage.type.function.label.renpy
#     ^^^^^^^^^^^^^^^^ entity.name.function.label.renpy
    pass

define tr_dunder = __("Hello {b}world{/b}")
#                  ^^ support.function.translate.renpy
#                             ^ string.quoted.double.renpy meta.tag.renpy entity.name.tag.renpy

define kw_space = Character(color = "#fff")
#                           ^^^^^ variable.parameter.keyword-argument.python
#                                ^ - variable.parameter.keyword-argument.python

translate french style default font "f.ttf"
#^^^^^^^^ keyword.declaration.translate.renpy
#         ^^^^^^ entity.name.type.language.renpy
#                ^^^^^ storage.type.style.renpy
#                      ^^^^^^^ entity.name.type.style.base.renpy
#                              ^^^^ support.type.property-name.style.renpy

translate french style my_text is default:
#                ^^^^^ storage.type.style.renpy
#                      ^^^^^^^ entity.name.type.style.base.renpy
#                              ^^ keyword.other.style.renpy
#                                 ^^^^^^^ entity.name.type.style.base.renpy
    color "#fff"
#   ^^^^^ meta.block.style.renpy support.type.property-name.style.renpy - variable.other.character.renpy

label audit_regressions:
    #region Indented Region
#^^^ - comment.line.number-sign.renpy
#   ^^^^^^^ comment.line.number-sign.renpy punctuation.definition.tag.region.renpy
    #endregion

    $ same_indent_sum = 1 + \
    2
#   ^ meta.embedded.line.python source.python meta.number.integer.decimal.python constant.numeric.value.python
    $ after_expr_cont = "hi" \
        + "there"
#       ^ meta.embedded.line.python source.python keyword.operator.arithmetic.python

    if a and \
        b:
#        ^ punctuation.section.block.begin.renpy
        e "hi" \
            with dissolve
#           ^^^^ meta.statement.say.renpy keyword.control.flow.renpy

    e "Hello [name"
#                 ^ string.quoted.double.renpy punctuation.definition.string.end.renpy - meta.interpolation.renpy
    e "Recovers after unclosed interpolation"
#   ^ variable.other.character.renpy - string
#     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ string.quoted.double.renpy

    e "Wait {a=foo" (x={1})
#                 ^ string.quoted.double.renpy punctuation.definition.string.end.renpy - meta.tag.anchor.renpy
#                    ^ variable.parameter.keyword-argument.python - string
    e "Hello {col world {b}bold{/b}"
#            ^^^^ meta.tag.unclosed.renpy
#                        ^ meta.tag.renpy entity.name.tag.renpy
    e "Hello {col= world {b}bold{/b}"
#            ^^^^^ meta.tag.custom.renpy
#                         ^ meta.tag.renpy entity.name.tag.renpy
    e "{#It's ok}"
#      ^^^^^^^^^^ meta.tag.comment.renpy
    e '{#Say "hi"}'
#      ^^^^^^^^^^^ meta.tag.comment.renpy
    e "Say \"hi\" \\"
#          ^^ constant.character.escape.renpy
#                 ^^ constant.character.escape.renpy
#                   ^ punctuation.definition.string.end.renpy
    e """Say "hi" {b}bold{/b}"""
#                  ^ string.quoted.triple.double.renpy meta.tag.renpy entity.name.tag.renpy
    e r"C:\new\[var]\{b}[[lit]]"
#         ^^^^ string.quoted.double.renpy - constant.character.escape.renpy
#              ^ string.quoted.double.renpy meta.interpolation.renpy punctuation.section.interpolation.begin.renpy
#                    ^ string.quoted.double.renpy meta.tag.renpy punctuation.definition.tag.begin.renpy
#                       ^^ string.quoted.double.renpy constant.character.escape.renpy
    e "{axis:weight=200}{instance=heavy}{=my_style}x{/=my_style}{bt}"
#       ^^^^ meta.tag.feature.renpy entity.name.tag.renpy
#            ^^^^^^ meta.tag.feature.renpy entity.other.attribute-name.renpy
#                        ^^^^^^^^ meta.tag.renpy entity.name.tag.renpy
#                                                      ^^^^^^^^ meta.tag.end.renpy entity.name.type.style.base.renpy
#                                                                ^^ meta.tag.custom.renpy entity.name.tag.custom.renpy

    show bg phone screen at left
#                 ^^^^^^ - keyword.other.screen.renpy
#                        ^^ keyword.control.flow.renpy - variable.function.screen.renpy
    hide bg phone screen with dissolve
#                 ^^^^^^ - keyword.other.screen.renpy
#                        ^^^^ keyword.control.flow.renpy - variable.function.screen.renpy
    show text "Hi {b}world{/b}" at truecenter
#        ^^^^ keyword.other.text.renpy
#                  ^ string.quoted.double.renpy meta.tag.renpy entity.name.tag.renpy
    call screen my_scr with fade
#               ^^^^^^ variable.function.screen.renpy
#                      ^^^^ keyword.control.flow.renpy
#                           ^^^^ - variable.function.label.renpy
    jump expression obj.target
#        ^^^^^^^^^^ keyword.control.flow.renpy
#                   ^^^ - variable.function.label.renpy
#                       ^^^^^^ variable.other.member.python - variable.function.label.renpy
    call expression get_lbl() pass (1, 2) from _call_1
#                   ^^^^^^^ variable.function.python - variable.function.label.renpy
#                             ^^^^ keyword.control.flow.renpy
#                                         ^^^^ keyword.control.flow.renpy
#                                              ^^^^^^^ variable.function.label.renpy
    call my_lbl with dissolve
#        ^^^^^^ variable.function.label.renpy
#               ^^^^ keyword.control.flow.renpy
#                    ^^^^^^^^ - variable.function.label.renpy
    play music "bgm/[01]_theme.ogg"
#              ^^^^^^^^^^^^^^^^^^^^ string.quoted.double.python - meta.interpolation.renpy

    menu:
        "Go" if room == "hall [not_interp]":
#       ^^^^ meta.menu.option.renpy string.quoted.double.renpy
#                       ^^^^^^^^^^^^^^^^^^^ meta.menu.option.renpy string.quoted.double.python - meta.interpolation.renpy
            pass
        """She said "hello""":
#       ^^^^^^^^^^^^^^^^^^^^^ meta.menu.option.renpy string.quoted.triple.double.renpy
            pass

screen say(
#      ^^^ entity.name.function.screen.builtin.renpy support.function.builtin.renpy
    who,
    what
#   ^^^^ variable.parameter.python
):
    for item in items index item.id:
#                     ^^^^^ meta.block.screen.renpy keyword.other.screen.renpy
        textbutton "Foo" style style.button["Foo"] action Function(renpy.notify, "hi")
#                        ^^^^^ meta.block.screen.renpy variable.parameter.screen.renpy
#                              ^^^^^ meta.block.screen.renpy support.module.renpy
#                                    ^^^^^^ meta.block.screen.renpy variable.other.member.python
#                                                                  ^^^^^ meta.block.screen.renpy support.module.renpy
        text obj.method()
#                ^^^^^^ meta.block.screen.renpy variable.function.python
    for index in range(10):
#       ^^^^^ meta.block.screen.renpy - keyword.other.screen.renpy
        text str(index)
    textbutton "Go" action Jump("start") at transform:
#                   ^^^^^^ meta.block.screen.renpy meta.statement.screen.renpy variable.parameter.screen.renpy
        alpha 0.5
#       ^^^^^ meta.block.atl.renpy entity.other.attribute-name.atl.renpy

screen start(x = 1):
#      ^^^^^ entity.name.function.screen.renpy - support.function.builtin.renpy
#            ^ variable.parameter.python
#             ^ - variable.parameter.python
    pass

transform extra_events:
    on default, insensitive, selected, selected_insensitive:
#      ^^^^^^^ support.function.event.renpy
#               ^^^^^^^^^^^ support.function.event.renpy
#                            ^^^^^^^^ support.function.event.renpy
#                                      ^^^^^^^^^^^^^^^^^^^^ support.function.event.renpy
        alpha 0.5

testsuite depth_suite:
    before testcase depth 0:
#                   ^^^^^ meta.block.test.renpy support.type.property-name.test.renpy
        if screen "say":
#                      ^ meta.block.test.renpy punctuation.section.block.begin.renpy
            pass
