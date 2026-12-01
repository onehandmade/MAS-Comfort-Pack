# Gentle Quit - a Monika After Story submod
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

# Option - edit this value if you like:
#   True  = Monika also skips her "you closed me suddenly" reload dialogue and
#           greets you normally.
#   False = she still comments on it, but nothing is lost.
# (init -500 = runs before MAS builds its greetings at init 5, so the saved
#  quit flags already look like a normal close by the time MAS reads them.)

init -990 python in mas_submod_utils:
    Submod(
        author="Dani",
        name="Gentle Quit",
        description="Closing the game without a goodbye no longer costs affection or needs an apology.",
        version="0.0.1"
    )

init -500 python:
    gentlequit_skip_reload_dialogue = True

    # only touch an existing save (a brand new game has no player name yet)
    if persistent.playername and not persistent.closed_self:
        persistent.closed_self = True
        if gentlequit_skip_reload_dialogue:
            persistent._mas_game_crashed = True
