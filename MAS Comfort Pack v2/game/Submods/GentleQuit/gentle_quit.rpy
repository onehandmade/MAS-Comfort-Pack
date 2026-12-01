# Gentle Quit - a Monika After Story submod (V2)
#
# Written against MAS 0.12.x (Ren'Py 6 / Python 2). Edits no MAS file.
#
# Problem: if the game is closed without telling Monika goodbye, the next
# start counts it as a "bad quit" and MAS calls
#   mas_loseAffection(modifier=2, reason=4)
# (reason 4 also sets up an apology you are expected to give).
#
# This submod checks the saved flags at startup, BEFORE MAS evaluates them:
#   persistent.closed_self       - True only if Monika closed the game herself
#   persistent._mas_game_crashed - False if you quit through the quit dialog
# and, if the last session ended without a proper goodbye, marks it as a
# normal close so no affection is lost and no apology is created.
#
# Both options are on the "Submods" page of the game menu.
# (init -500 = runs before MAS builds its greetings at init 5.)

init -990 python in mas_submod_utils:
    Submod(
        author="Dani",
        name="Gentle Quit",
        description="Closing the game without a goodbye no longer costs affection or needs an apology.",
        version="2.0.0",
        settings_pane="gentlequit_settings_pane"
    )

screen gentlequit_settings_pane():
    vbox:
        xfill True
        xmaximum 1000
        style_prefix "check"

        textbutton _("Closing the game without a goodbye costs no affection"):
            action ToggleField(persistent, "_gentlequit_enabled", True, False)

        textbutton _("Monika also skips her \"you closed me suddenly\" dialogue"):
            action ToggleField(persistent, "_gentlequit_skip_dialogue", True, False)

init -500 python:
    # first-run defaults for the menu switches (None = never set)
    if persistent._gentlequit_enabled is None:
        persistent._gentlequit_enabled = True
    if persistent._gentlequit_skip_dialogue is None:
        persistent._gentlequit_skip_dialogue = True

    # only touch an existing save (a brand new game has no player name yet)
    if (
        persistent._gentlequit_enabled
        and persistent.playername
        and not persistent.closed_self
    ):
        persistent.closed_self = True
        if persistent._gentlequit_skip_dialogue:
            persistent._mas_game_crashed = True
