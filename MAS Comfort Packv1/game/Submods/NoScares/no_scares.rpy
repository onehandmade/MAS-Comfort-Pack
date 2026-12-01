# No Scares - a Monika After Story submod
#
# Turns off the scary content in MAS (written against MAS 0.12.x, Ren'Py 6 /
# Python 2). It does NOT edit any MAS file; it only sets MAS's own flags and
# locks MAS's own scary events each time MAS starts.
#
# What it turns off:
#   - jump scares inside the scary stories (they only fire when
#     persistent._mas_pm_likes_spoops is True, or mas_full_scares is True)
#   - the Sayori / Yuri / Natsuki "name scare" easter eggs
#     (persistent._mas_disable_eggs)
#   - the glitch greeting (greeting_glitch) and the ghost greeting
#     (greeting_ghost, which also force-quits the game)
#   - the random "Horror genre" topic (so Monika stops re-asking about it)
#   - the scary story entries themselves

init -990 python in mas_submod_utils:
    Submod(
        author="Dani",
        name="No Scares",
        description="Turns off jump scares, glitch/ghost greetings, name scares and scary stories.",
        version="0.0.1"
    )

init 999 python:

    def _noscares_apply():
        # 1) global flags MAS itself checks
        persistent._mas_pm_likes_spoops = False
        persistent._mas_disable_eggs = True
        store.mas_full_scares = False

        # 2) greetings with glitch / ghost scares
        for _lbl in ("greeting_glitch", "greeting_ghost"):
            mas_lockEVL(_lbl, "GRE")

        # 3) stop Monika randomly bringing up the horror topic
        mas_hideEVL("monika_horror", "EVE", derandom=True)

        # 4) lock every story MAS categorizes as scary
        for _lbl, _ev in store.mas_stories.story_database.iteritems():
            _cat = getattr(_ev, "category", None)
            if _cat and store.mas_stories.TYPE_SCARY in _cat:
                mas_lockEVL(_lbl, "STY")

    # runs every time MAS (re)starts its main loop, so anything MAS
    # unlocks later (e.g. holiday content) gets locked again
    @store.mas_submod_utils.functionplugin("ch30_reset", priority=900)
    def _noscares_reset():
        _noscares_apply()
